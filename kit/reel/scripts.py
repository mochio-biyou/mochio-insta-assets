def ch(top, e="bob", kind="clean", w=560):
    return f'<img class="ch" data-e="{e}" src="../assets/mochio_{kind}.png" style="top:{top}px;width:{w}px;left:{(1080-w)//2}px">'
def a(top, cls, txt, e="up", t=0):
    return f'<div class="a {cls}" data-e="{e}" data-t="{t}" style="top:{top}px">{txt}</div>'
AT = '<div class="at">@mochio_mens_biyou</div>'
def ng(n, total, bad, good, dur=1.9):
    return dict(dur=dur, bg="blue", html=a(310,"",f'<span class="pill">{n} / {total}</span>',"punch")
      + '<div class="x" data-e="stamp" data-t=".3" style="top:430px;left:330px;opacity:0"><span style="display:block;opacity:.38">[X420]</span></div>' + a(470,"h",bad,"punch")
      + a(930,"m",f'<span class="box ok"><b>{good}</b></span>',"up",.6) + ch(1190,w=330) + AT)
def step(n, title, sub, dur=2.3, bg="blue", kind="clean", my=1180, mw=340):
    return dict(dur=dur, bg=bg, html=a(310,"",f'<span class="pill">{n}</span>',"punch") + a(480,"h",title,"punch")
      + a(890,"s",f'<span class="box">{sub}</span>',"up",.35) + ch(my,kind=kind,w=mw) + AT)

R = {}
R["reel_post03"] = [
  dict(dur=1.2,bg="yel",html=a(330,"m","その洗顔、","punch")+a(500,"hh","ニキビ肌に<br>NGかも","punch").replace("hh","hh\" id=\"q")+ch(1090,"shake")),
  dict(dur=1.1,bg="navy",html=a(420,"h","いくつ","punch")+a(620,"h y","当てはまる？","punch",.0)+ch(1000)),
  ng(1,5,"ゴシゴシ<br>こする","泡でなでる"),
  ng(2,5,"熱いお湯で<br>洗う","ぬるま湯"),
  ng(3,5,"1日に<br>何回も","朝と夜だけ"),
  ng(4,5,"すすぎが<br>雑","生え際・あごも"),
  ng(5,5,"タオルで<br>こする","押さえるだけ"),
  dict(dur=2.6,bg="yel",html=a(340,"m","じゃあ、","punch")+a(490,"h","何で洗う？","punch")+a(790,"s",'<span class="box"><b>「初心者スキンケア」</b>の<br>投稿も見てね</span>',"up",.35)+ch(1130,w=430)+AT),
]
R["reel_post04"] = [
  dict(dur=1.2,bg="yel",html=a(340,"m","スキンケア","punch")+a(500,"hh","結局、<br>何買う？","punch")+ch(1090,"shake")),
  dict(dur=1.3,bg="navy",html=a(400,"m","バイト代でそろう","punch")+a(570,"hh y","この3つ","punch")+a(860,"k","全部ドラッグストアの定番","up",.2)+ch(1040)),
  step("1　洗う",'メンズ<br>ビオレ','泡タイプ薬用<br>アクネケア洗顔<br><b class="mk">泡で出るからラク</b>',2.5,my=1255,mw=280),
  step("2　保湿",'ウーノ','スキンケアタンク<br><b class="mk">化粧水も乳液も1本で</b>',2.5),
  step("3　日焼け止め",'スキン<br>アクア','ヒアルロンセラムUV<br><b class="mk">石けんで落とせる</b>',2.5),
  dict(dur=2.2,bg="blue",html=a(330,"m","ニキビが<br>気になる人は","punch")+a(640,"s",'<span class="box">保湿はこれも候補<br><b style="font-size:70px">イハダ 薬用<br>うるおいローション</b></span>',"up",.3)+ch(1150,w=360)+AT),
  dict(dur=2.2,bg="yel",html=a(400,"h","買う前に","punch")+a(600,"hh",'<span style="font-size:180px">保存してね</span>',"punch")+a(880,"k","肌に合わないときは無理しないでね","up",.4).replace('class="a k"','class="a s"')+ch(1080,w=440)+AT),
]
R["reel_only01"] = [
  dict(dur=1.4,bg="yel",html=a(320,"m","朝のヒゲ剃り","punch")+a(480,"h","この順番<br>じゃない？","punch")+a(880,"m",'<span class="box">剃る → 洗顔</span>',"punch")+ch(1130,"shake","beard",470)),
  dict(dur=1.2,bg="red",html=a(560,"h",'<span class="box">剃る → 洗顔</span>',"punch")+'<div class="x" data-e="stamp" data-t=".15" style="top:440px;left:310px;opacity:0">[X460]</div>'+a(960,"hh","逆！","pop",.4)),
  step("1",'先に洗顔','ヒゲが水分をふくんで<br><b class="mk">やわらかくなる</b>'),
  step("2",'フォームを<br>塗る','乾いた肌に<br><b class="mk">そのまま刃はNG</b>'),
  step("3",'上から<br>下へ','毛の流れに沿って<br><b class="mk">力は入れない</b>'),
  step("4",'流して<br>保湿','サボると<br><b class="mk">ヒリヒリしやすい</b>'),
  dict(dur=2.6,bg="yel",html=a(320,"k",'<span class="pill">正しい順番</span>',"punch")+a(470,"h","洗顔","punch")+a(650,"h","↓ 剃る","up",.2)+a(830,"h","↓ 保湿","up",.4)+a(1060,"k","保存して、明日やってみよう","up",.7)+ch(1190,w=360)+a(1540,"","※カミソリで剃る場合","punch").replace('style="','style="font-size:36px;')),
]
R["reel_only02"] = [
  dict(dur=1.3,bg="yel",html=a(330,"k",'<span class="pill">二十歳の集い</span>',"punch")+a(480,"hh","その写真<br>一生残る","punch")+ch(1080,"shake")),
  dict(dur=1.2,bg="navy",html=a(400,"h","今からでも","punch")+a(600,"h y","間に合う3つ","punch")+ch(980)),
  step("1",'眉の下だけ<br>整える','形は変えない<br><b class="mk">はみ出た毛だけでいい</b>',2.4),
  step("2",'唇と肌を<br>保湿','カサカサは<br><b class="mk">写真で意外と目立つ</b>',2.4),
  step("3",'爪・鼻毛・<br>剃り残し','当日の朝じゃなく<br><b class="mk">前の日に見ておく</b>',2.4),
  dict(dur=2.3,bg="red",html=a(330,"k",'<span class="pill">これはNG</span>',"punch")+a(480,"h","前日に<br>新しい<br>スキンケア","punch")+a(1060,"s",'<span class="box">肌に合わないと、当日困る</span>',"up",.4)+ch(1240,w=300)),
  dict(dur=2.2,bg="yel",html=a(340,"h","一緒に行く","punch")+a(520,"h","友達にも","punch")+a(700,"h","送ってね","punch")+ch(960,w=480)+AT),
]
def aru(n, txt, cls="h"):
    return dict(dur=2.0,bg="blue" if n%2 else "navy",html=a(320,"",f'<span class="pill">あるある {n}</span>',"punch")+a(500,cls,txt,"punch")+ch(1090,"shake" if n%2 else "bob",w=480)+AT)
R["reel_only03"] = [
  dict(dur=1.4,bg="yel",html=a(330,"m","美容を始めた男子","punch")+a(500,"hh","だいたい<br>こうなる","punch")+ch(1070,"shake")),
  aru(1,"鏡を見る回数<br>が増える"), aru(2,"ドラッグストア<br>で30分迷う".replace("ドラッグストア",'<span style="font-size:130px">ドラッグストア</span>')),
  aru(3,"友達の肌まで<br>気になりだす"), aru(4,'<span style="font-size:132px">日焼け止めで<br>勝った気になる</span>'),
  aru(5,"「何使ってる？」<br>って聞かれ待ち".replace("「何使ってる？」",'<span style="font-size:116px">「何使ってる？」</span>').replace("って聞かれ待ち",'<span style="font-size:116px">って聞かれ待ち</span>')),
  dict(dur=2.3,bg="yel",html=a(380,"m","1つでも当てはまる","punch")+a(540,"h","友達に<br>送ってね","punch")+ch(960,w=480)+AT),
]
# ニキビ肌に は 5文字なので少し小さく
R["reel_post03"][0]["html"] = R["reel_post03"][0]["html"].replace('id="q"','').replace("ニキビ肌に",'<span style="font-size:185px">ニキビ肌に</span>')
