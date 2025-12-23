from newspaper import Article
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import re

class ArticleExtractor:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    
    def extract_content(self, url):
        """Extrai conteúdo limpo de uma URL"""
        try:
            if not self._is_valid_url(url):
                return {'error': 'URL inválida. Use formato: https://exemplo.com'}
            
            article = Article(url)
            article.download()
            article.parse()
            
            if not article.text or len(article.text) < 100:
                return {'error': 'Não foi possível extrair conteúdo significativo desta URL. Tente outro link.'}
            
            paragraphs = self._clean_and_split(article.text)
            
            if len(paragraphs) < 5:
                paragraphs = self._extract_aggressive(article.html)
            
            if not paragraphs or len(paragraphs) == 0:
                paragraphs = self._clean_and_split(article.text)
            
            domain = self._extract_domain(url)
            
            content = {
                'title': article.title or 'Título não encontrado',
                'authors': article.authors if article.authors else ['Autor não identificado'],
                'date': self._format_date(article.publish_date),
                'text': paragraphs,
                'url': url,
                'domain': domain,
                'image': article.top_image if article.top_image else None,
                'summary': article.meta_description or '',
            }
            
            return content
            
        except Exception as e:
            error_message = str(e)
            
            if 'ConnectionError' in error_message or 'Timeout' in error_message:
                return {'error': 'Não foi possível conectar ao site. Verifique sua conexão ou tente outro link.'}
            elif 'HTTPError' in error_message:
                return {'error': 'O site não permitiu o acesso. Tente outro link.'}
            else:
                return {'error': f'Erro ao extrair conteúdo: {error_message}'}
    
    def _is_valid_url(self, url):
        """Valida se a URL está em formato correto"""
        url_pattern = re.compile(
            r'^https?://'
            r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'
            r'localhost|'
            r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
            r'(?::\d+)?'
            r'(?:/?|[/?]\S+)$', re.IGNORECASE)
        return url_pattern.match(url) is not None
    
    def _extract_domain(self, url):
        """Extrai o domínio da URL"""
        match = re.search(r'https?://(?:www\.)?([^/]+)', url)
        return match.group(1) if match else 'Fonte desconhecida'
    
    def _format_date(self, date):
        """Formata a data"""
        if not date:
            return 'Data não disponível'
        
        if isinstance(date, datetime):
            return date.strftime('%d/%m/%Y')
        
        return str(date)
    
    def _clean_and_split(self, text):
        """Limpa e divide o texto em parágrafos"""
        paragraphs = []
        
        for line in text.split('\n'):
            line = line.strip()
            if len(line) > 20:
                paragraphs.append(line)
        
        return paragraphs
    
    def _extract_aggressive(self, html):
        """Extração agressiva quando newspaper3k falha"""
        try:
            soup = BeautifulSoup(html, 'html.parser')
            
            for tag in soup.find_all(['script', 'style', 'nav', 'footer', 'noscript']):
                tag.decompose()
            
            paragraphs = []
            
            for tag in soup.find_all(['p', 'li']):
                text = tag.get_text(strip=True)
                
                if len(text) < 25:
                    continue
                
                parent_class = str(tag.parent.get('class', [])).lower()
                parent_id = tag.parent.get('id', '').lower()
                
                is_nav = any(x in parent_class for x in ['nav', 'menu', 'header', 'breadcrumb'])
                is_sidebar = any(x in parent_class for x in ['sidebar', 'widget', 'ad', 'related', 'comment', 'social'])
                is_footer = any(x in parent_class for x in ['footer', 'copyright'])
                
                if is_nav or is_sidebar or is_footer:
                    continue
                
                if self._is_valid_paragraph(text):
                    if text not in paragraphs:
                        paragraphs.append(text)
            
            return paragraphs[:150]
        except:
            return []
    
    def _is_valid_paragraph(self, text):
        """Valida se é um parágrafo legítimo"""
        skip_patterns = [
            r'(?i)^(assine|login|compartilhe|salvar|copyright)',
            r'(?i)^(comentários|tags|autor|fonte|enviado)',
            r'(?i)(benefício do assinante|recurso exclusivo)',
            r'(?i)(acessos por dia|assinantes podem)',
        ]
        
        for pattern in skip_patterns:
            if re.search(pattern, text):
                return False
        
        return True
