import sqlite3,pathlib,hashlib,json,unicodedata,re,collections,sys
R=pathlib.Path(__file__).resolve().parent
# Seed vocabulary for retrieval, not a verified mineral reference.
SEEDS="""quartz|石英|水晶|クォーツ|クオーツ|煙水晶|紫水晶|アメシスト|アメジスト|黄水晶|シトリン
corundum|コランダム|鋼玉|ルビー|サファイア
diamond|ダイヤモンド|金剛石
calcite|方解石|カルサイト
aragonite|霰石|アラゴナイト
fluorite|蛍石|フローライト|フルオライト
pyrite|黄鉄鉱|パイライト
chalcopyrite|黄銅鉱|カルコパイライト
galena|方鉛鉱|ガレナ
sphalerite|閃亜鉛鉱
hematite|赤鉄鉱|ヘマタイト
magnetite|磁鉄鉱|マグネタイト
goethite|針鉄鉱
malachite|孔雀石|マラカイト
azurite|藍銅鉱|アズライト
cuprite|赤銅鉱
native-copper|自然銅
native-gold|自然金
native-silver|自然銀
sulfur|自然硫黄
graphite|石墨|グラファイト
gypsum|石膏|せっこう|セレナイト
anhydrite|硬石膏
halite|岩塩
barite|重晶石
celestine|天青石
dolomite|苦灰石|ドロマイト
magnesite|菱苦土石
siderite|菱鉄鉱
rhodochrosite|菱マンガン鉱|ロードクロサイト
smithsonite|菱亜鉛鉱
cerussite|白鉛鉱
anglesite|硫酸鉛鉱
topaz|トパーズ|黄玉
beryl|緑柱石|ベリル|エメラルド|アクアマリン
chrysoberyl|金緑石|クリソベリル|アレキサンドライト
spinel|スピネル|尖晶石
zircon|ジルコン|風信子石
rutile|金紅石|ルチル
anatase|鋭錐石
brookite|板チタン石
ilmenite|チタン鉄鉱
titanite|くさび石|チタン石
apatite-group|燐灰石|リン灰石|アパタイト
tourmaline-group|電気石|トルマリン
garnet-group|ざくろ石|柘榴石|ガーネット
almandine|鉄ばんざくろ石
pyrope|苦ばんざくろ石
grossular|灰ばんざくろ石
olivine-group|かんらん石|橄欖石|オリビン|ペリドット
forsterite|苦土かんらん石
fayalite|鉄かんらん石
jadeite|ひすい輝石|ヒスイ輝石|翡翠輝石
nephrite|ネフライト|軟玉
diopside|透輝石|ダイオプサイド
enstatite|頑火輝石
augite|普通輝石
spodumene|リチア輝石|スポジュメン|クンツァイト
aegirine|錐輝石
glaucophane|藍閃石
actinolite|緑閃石|陽起石
tremolite|透閃石
hornblende-group|普通角閃石|ホルンブレンド
muscovite|白雲母|マスコバイト
biotite-group|黒雲母|バイオタイト
phlogopite|金雲母
lepidolite|リチア雲母
orthoclase|正長石
microcline|微斜長石|アマゾナイト
albite|曹長石
anorthite|灰長石
plagioclase-group|斜長石|ラブラドライト
kaolinite|カオリナイト|カオリン
talc|滑石|タルク
serpentine-group|蛇紋石|サーペンティン
chlorite-group|緑泥石
epidote|緑れん石|緑簾石|エピドート
zoisite|ゆうれん石|ゾイサイト|タンザナイト
kyanite|藍晶石|カイヤナイト
andalusite|紅柱石|アンダルサイト
sillimanite|珪線石|けい線石
staurolite|十字石
cordierite|菫青石|アイオライト
lazurite|青金石|ラズライト
sodalite|方ソーダ石|ソーダライト
hauyne|アウイン|アウィン
turquoise|トルコ石|ターコイズ
variscite|バリッシャー石
chrysocolla|珪孔雀石|クリソコラ
prehnite|ぶどう石|プレナイト
zeolite-group|沸石|ゼオライト
analcime|方沸石
natrolite|ソーダ沸石
stilbite|束沸石
heulandite|輝沸石
cinnabar|辰砂|シンナバー
realgar|雄黄
orpiment|雌黄
stibnite|輝安鉱
molybdenite|輝水鉛鉱
cassiterite|錫石
wolframite-group|鉄マンガン重石
scheelite|灰重石
chromite|クロム鉄鉱
pentlandite|硫鉄ニッケル鉱
bornite|斑銅鉱
chalcocite|輝銅鉱
covellite|銅藍
bismuth|自然蒼鉛|自然ビスマス
uraninite|閃ウラン鉱
monazite-group|モナズ石|モナザイト
xenotime-group|ゼノタイム
wulfenite|モリブデン鉛鉱
vanadinite|バナジン鉛鉱
pyromorphite|緑鉛鉱
adamite|アダム鉱
conichalcite|コニカルコ石|コニカルコ岩
erythrite|コバルト華
annabergite|ニッケル華
dioptase|翠銅鉱|ダイオプテーズ
hemimorphite|異極鉱
hydrozincite|水亜鉛土
willemite|珪亜鉛鉱
vesuvianite|ベスブ石|ベスビアナイト
axinite-group|斧石
datolite|ダンブリ石
danburite|ダンビュライト
phenakite|フェナカイト
benitoite|ベニト石
euclase|ユークレース
hiddenite|ヒデナイト
scapolite-group|柱石
pumice|軽石
opal|蛋白石|オパール
chalcedony|玉髄|カルセドニー|瑪瑙|メノウ
obsidian|黒曜石|オブシディアン
amber|琥珀|アンバー
lapis-lazuli|ラピスラズリ
jasper|碧玉|ジャスパー
moonstone|月長石|ムーンストーン"""
def norm(s):return unicodedata.normalize('NFKC',s).casefold()
def main():
 c=sqlite3.connect(R/'fixture.sqlite3',timeout=30)
 c.executescript("""CREATE TABLE IF NOT EXISTS entity_candidates(id TEXT PRIMARY KEY,label TEXT,kind TEXT,status TEXT);
 CREATE TABLE IF NOT EXISTS alias_candidates(id TEXT,alias TEXT,PRIMARY KEY(id,alias));
 CREATE TABLE IF NOT EXISTS mentions(id TEXT,path TEXT,page INTEGER,alias TEXT,occurrences INTEGER,PRIMARY KEY(id,path,page,alias));
 CREATE TABLE IF NOT EXISTS property_candidates(id TEXT,path TEXT,page INTEGER,property TEXT,value TEXT,unit TEXT,association TEXT,status TEXT,PRIMARY KEY(id,path,page,property,value));
 CREATE TABLE IF NOT EXISTS cooccurrences(a TEXT,b TEXT,page_count INTEGER,PRIMARY KEY(a,b));
 CREATE TABLE IF NOT EXISTS extraction_state(path TEXT,page INTEGER,text_sha TEXT,version TEXT,PRIMARY KEY(path,page));
 """)
 vocab={}
 for line in SEEDS.splitlines():
  i,*a=line.split('|')
  # Unresolved types and aliases deliberately not promoted to canonical minerals.
  vocab[i]=a
 terms=sorted([(norm(a),i,a) for i,aa in vocab.items() for a in aa],key=lambda x:-len(x[0]))
 # Longest matches, avoiding nested aliases for each match.
 pat=re.compile('|'.join(re.escape(t[0]) for t in terms))
 lookup=collections.defaultdict(list)
 for k,i,a in terms:lookup[k].append((i,a))
 rows=c.execute('SELECT path,page,text_sha,body FROM pages ORDER BY path,page').fetchall()
 pending=[x for x in rows if not c.execute("SELECT 1 FROM extraction_state WHERE path=? AND page=? AND text_sha IS ? AND version='v2'",x[:3]).fetchone()]
 with c:
  for i,aa in vocab.items():
   c.execute('INSERT OR IGNORE INTO entity_candidates VALUES(?,?,?,?)',(i,aa[0],'unresolved_taxonomy','unverified'))
   c.executemany('INSERT OR IGNORE INTO alias_candidates VALUES(?,?)',[(i,a) for a in aa])
  for path,page,h,s in pending[:480]:
   text=norm(s)
   counts=collections.Counter(x for m in pat.finditer(text) for x in lookup[m.group()])
   c.execute('DELETE FROM mentions WHERE path=? AND page=?',(path,page))
   c.execute('DELETE FROM property_candidates WHERE path=? AND page=?',(path,page))
   c.executemany('INSERT INTO mentions VALUES(?,?,?,?,?)',[(i,path,page,a,k) for (i,a),k in counts.items()])
   ids={i for i,a in counts}
   # Numeric property candidates only: if multiple IDs, association remains unresolved.
   for prop,patt,unit,lo,hi in [('mohs_hardness',r'(?:モース\s*)?硬\s*度\s*[:：】\]】]?\s*(\d+(?:\.\d+)?(?:\s*[~〜～－-]\s*\d+(?:\.\d+)?)?)','Mohs',1,10),('specific_gravity',r'比\s*重\s*[:：】\]]?\s*(\d+(?:\.\d+)?(?:\s*[~〜～－-]\s*\d+(?:\.\d+)?)?)','',0.5,23)]:
    for m in re.finditer(patt,text):
     value=re.sub(r'\s+','',m.group(1))
     nums=[float(x) for x in re.findall(r'\d+(?:\.\d+)?',value)]
     if not nums or not all(lo<=x<=hi for x in nums):continue
     i=next(iter(ids)) if len(ids)==1 else 'unassigned'
     c.execute('INSERT OR IGNORE INTO property_candidates VALUES(?,?,?,?,?,?,?,?)',(i,path,page,prop,value,unit,'single-page-mention-only' if len(ids)==1 else 'ambiguous','unverified'))
   c.execute('INSERT OR REPLACE INTO extraction_state VALUES(?,?,?,?)',(path,page,h,'v2'))
  c.execute('DELETE FROM cooccurrences')
  c.execute("""INSERT INTO cooccurrences SELECT a.id,b.id,count(*) FROM (SELECT DISTINCT id,path,page FROM mentions) a JOIN (SELECT DISTINCT id,path,page FROM mentions) b ON a.path=b.path AND a.page=b.page AND a.id<b.id GROUP BY a.id,b.id""")
 # No original OCR in output; private database remains on PC.
 count=lambda q:c.execute(q).fetchone()[0]
 result={'stage':'02_candidate_extraction','total_pages':len(rows),'processed_pages':count('SELECT count(*) FROM extraction_state'),'vocabulary_entries':len(vocab),'matched_entity_candidates':count('SELECT count(DISTINCT id) FROM mentions'),'mention_records':count('SELECT count(*) FROM mentions'),'numeric_property_candidates':count('SELECT count(*) FROM property_candidates'),'cooccurrence_edges':count('SELECT count(*) FROM cooccurrences'),'verified_minerals':count('SELECT count(*) FROM minerals WHERE verified=1'),'sparse_pages':count('SELECT count(*) FROM pages WHERE chars<50'),'unclassified_pages':count("SELECT count(*) FROM pages WHERE category=''"),'quality_validation':'not yet measured against manually transcribed ground truth','status':'candidate_extraction_complete' if not pending[480:] else 'candidate_extraction_running','next_action':'Complete all pages, then independently verify name/alias/taxonomy and property candidates; no candidate is a verified fact. Build specialist QA and public product only from verified rights-cleared facts.'}
 result['integrity']=count("SELECT count(*) FROM pragma_integrity_check WHERE integrity_check='ok'")
 target=R/'extraction-status.json'
 serialized=json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)
 if not target.exists() or target.read_text(encoding='utf-8')!=serialized:
  tmp=target.with_suffix('.tmp');tmp.write_text(serialized,encoding='utf-8');tmp.replace(target)
 print(json.dumps(result,ensure_ascii=False))
 c.close()
if __name__=='__main__':main()

