import subprocess,re,html,sys
U='https://cead.minsegpublica.gob.cl/wp-content/themes/gobcl-wp-master/data/get_estadisticas_delictuales.php'
MN=['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre']
def q(anio,meses,sub=[],fam=[],grp=[],medida=1,tipo=1,sel=2):
    a=['medida=%s'%medida,'tipoVal=%s'%tipo,'seleccion=%s'%sel,'descarga=false']
    a+=['anio[]=%s'%x for x in anio]+['mes[]=%s'%m for m in meses]+['mes_nombres[]=%s'%MN[m-1] for m in meses]
    for k,L in(('familia',fam),('grupo',grp),('subgrupo',sub)):
        for i,n in L: a+=['%s[]=%s'%(k,i),'%s_nombres[]=%s'%(k,n)]
    c=['curl','-s','-m','40','-A','Mozilla/5.0 Chrome/140',U]
    for x in a: c+=['--data-urlencode',x.replace('[]=','[]=',1)]
    return subprocess.run(c,capture_output=True).stdout.decode('utf8','ignore')
def tabla(h):
    return [[re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',c))).strip() for c in re.findall(r'(?s)<t[dh][^>]*>(.*?)</t[dh]>',r)] for r in re.findall(r'(?s)<tr.*?</tr>',h)]
