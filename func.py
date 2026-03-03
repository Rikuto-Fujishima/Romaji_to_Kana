def convert(input):
	input=input.lower()
	stk=""
	hirakana=""
	katagana=""
	for i in input:
		if i in ['a','i','u','e','o','A','I','U','E','O']:
			stk+=i
			match stk:
				case 'a':
					hirakana += 'あ'
					katagana += 'ア'
				case 'i':
					hirakana += 'い'
					katagana += 'イ'
				case 'u':
					hirakana += 'う'
					katagana += 'ウ'
				case 'e':
					hirakana += 'え'
					katagana += 'エ'
				case 'o':
					hirakana += 'お'
					katagana += 'オ'
				case 'ka':
					hirakana += 'か'
					katagana += 'カ'
				case 'ki':
					hirakana += 'き'
					katagana += 'キ'
				case 'ku':
					hirakana += 'く'
					katagana += 'ク'
				case 'ke':
					hirakana += 'け'
					katagana += 'ケ'
				case 'ko':
					hirakana += 'こ'
					katagana += 'コ'
				case 'sa':
					hirakana += 'さ'
					katagana += 'サ'
				case 'si':
					hirakana += 'し'
					katagana += 'シ'
				case 'shi':
					hirakana += 'し'
					katagana += 'シ'
				case 'su':
					hirakana += 'す'
					katagana += 'ス'
				case 'se':
					hirakana += 'せ'
					katagana += 'セ'
				case 'so':
					hirakana += 'そ'
					katagana += 'ソ'
				case 'ta':
					hirakana += 'た'
					katagana += 'タ'
				case 'ti':
					hirakana += 'ち'
					katagana += 'チ'
				case 'chi':
					hirakana += 'ち'
					katagana += 'チ'
				case 'tsu':
					hirakana += 'つ'
					katagana += 'ツ'
				case 'tu':
					hirakana += 'つ'
					katagana += 'ツ'
				case 'te':
					hirakana += 'て'
					katagana += 'テ'
				case 'to':
					hirakana += 'と'
					katagana += 'ト'
				case 'na':
					hirakana += 'な'
					katagana += 'ナ'
				case 'ni':
					hirakana += 'に'
					katagana += 'ニ'
				case 'nu':
					hirakana += 'ぬ'
					katagana += 'ヌ'
				case 'ne':
					hirakana += 'ね'
					katagana += 'ネ'
				case 'no':
					hirakana += 'の'
					katagana += 'ノ'
				case 'ha':
					hirakana += 'は'
					katagana += 'ハ'
				case 'hi':
					hirakana += 'ひ'
					katagana += 'ヒ'
				case 'hu':
					hirakana += 'ふ'
					katagana += 'フ'
				case 'fu':
					hirakana += 'ふ'
					katagana += 'フ'
				case 'he':
					hirakana += 'へ'
					katagana += 'ヘ'
				case 'ho':
					hirakana += 'ほ'
					katagana += 'ホ'
				case 'ma':
					hirakana += 'ま'
					katagana += 'マ'
				case 'mi':
					hirakana += 'み'
					katagana += 'ミ'
				case 'mu':
					hirakana += 'む'
					katagana += 'ム'
				case 'me':
					hirakana += 'め'
					katagana += 'メ'
				case 'mo':
					hirakana += 'も'
					katagana += 'モ'
				case 'ya':
					hirakana += 'や'
					katagana += 'ヤ'
				case 'yu':
					hirakana += 'ゆ'
					katagana += 'ユ'
				case 'yo':
					hirakana += 'よ'
					katagana += 'ヨ'
				case 'ra':
					hirakana += 'ら'
					katagana += 'ラ'
				case 'ri':
					hirakana += 'り'
					katagana += 'リ'
				case 'ru':
					hirakana += 'る'
					katagana += 'ル'
				case 're':
					hirakana += 'れ'
					katagana += 'レ'
				case 'ro':
					hirakana += 'ろ'
					katagana += 'ロ'
				case 'wa':
					hirakana += 'わ'
					katagana += 'ワ'
				case 'wo':
					hirakana += 'を'
					katagana += 'ヲ'
				case 'ga':
					hirakana += 'が'
					katagana += 'ガ'
				case 'gi':
					hirakana += 'ぎ'
					katagana += 'ギ'
				case 'gu':
					hirakana += 'ぐ'
					katagana += 'グ'
				case 'ge':
					hirakana += 'げ'
					katagana += 'ゲ'
				case 'go':
					hirakana += 'ご'
					katagana += 'ゴ'
				case 'za':
					hirakana += 'ざ'
					katagana += 'ザ'
				case 'zi':
					hirakana += 'じ'
					katagana += 'ジ'
				case 'ji':
					hirakana += 'じ'
					katagana += 'ジ'
				case 'zu':
					hirakana += 'ず'
					katagana += 'ズ'
				case 'ze':
					hirakana += 'ぜ'
					katagana += 'ゼ'
				case 'zo':
					hirakana += 'ぞ'
					katagana += 'ゾ'
				case 'da':
					hirakana += 'だ'
					katagana += 'ダ'
				case 'di':
					hirakana += 'ぢ'
					katagana += 'ヂ'
				case 'du':
					hirakana += 'づ'
					katagana += 'ヅ'
				case 'de':
					hirakana += 'で'
					katagana += 'デ'
				case 'do':
					hirakana += 'ど'
					katagana += 'ド'
				case 'pa':
					hirakana += 'ぱ'
					katagana += 'パ'
				case 'pi':
					hirakana += 'ぴ'
					katagana += 'ピ'
				case 'pu':
					hirakana += 'ぷ'
					katagana += 'プ'
				case 'pe':
					hirakana += 'ぺ'
					katagana += 'ペ'
				case 'po':
					hirakana += 'ぽ'
					katagana += 'ポ'
				case 'ba':
					hirakana += 'ば'
					katagana += 'バ'
				case 'bi':
					hirakana += 'び'
					katagana += 'ビ'
				case 'bu':
					hirakana += 'ぶ'
					katagana += 'ブ'
				case 'be':
					hirakana += 'べ'
					katagana += 'ベ'
				case 'bo':
					hirakana += 'ぼ'
					katagana += 'ボ'
				case 'kya':
					hirakana += 'きゃ'
					katagana += 'キャ'
				case 'kyu':
					hirakana += 'きゅ'
					katagana += 'キュ'
				case 'kyo':
					hirakana += 'きょ'
					katagana += 'キョ'
				case 'gya':
					hirakana += 'ぎゃ'
					katagana += 'ギャ'
				case 'gyu':
					hirakana += 'ぎゅ'
					katagana += 'ギュ'
				case 'gyo':
					hirakana += 'ぎょ'
					katagana += 'ギョ'
				case 'sha':
					hirakana += 'しゃ'
					katagana += 'シャ'
				case 'sya':
					hirakana += 'しゃ'
					katagana += 'シャ'
				case 'shu':
					hirakana += 'しゅ'
					katagana += 'シュ'
				case 'syu':
					hirakana += 'しゅ'
					katagana += 'シュ'
				case 'syi':
					hirakana += 'しぃ'
					katagana += 'シィ'
				case 'sho':
					hirakana += 'しょ'
					katagana += 'ショ'
				case 'syo':
					hirakana += 'しょ'
					katagana += 'ショ'
				case 'ja':
					hirakana += 'じゃ'
					katagana += 'ジャ'
				case 'jya':
					hirakana += 'じゃ'
					katagana += 'ジャ'
				case 'ju':
					hirakana += 'じゅ'
					katagana += 'ジュ'
				case 'jyu':
					hirakana += 'じゅ'
					katagana += 'ジュ'
				case 'jyi':
					hirakana += 'じぃ'
					katagana += 'ジィ'
				case 'zyi':
					hirakana += 'じぃ'
					katagana += 'ジィ'
				case 'jo':
					hirakana += 'じょ'
					katagana += 'ジョ'
				case 'jyo':
					hirakana += 'じょ'
					katagana += 'ジョ'
				case 'cha':
					hirakana += 'ちゃ'
					katagana += 'チャ'
				case 'tya':
					hirakana += 'ちゃ'
					katagana += 'チャ'
				case 'chu':
					hirakana += 'ちゅ'
					katagana += 'チュ'
				case 'tyu':
					hirakana += 'ちゅ'
					katagana += 'チュ'
				case 'cho':
					hirakana += 'ちょ'
					katagana += 'チョ'
				case 'tyo':
					hirakana += 'ちょ'
					katagana += 'チョ'
				case 'dya':
					hirakana += 'ちゃ'
					katagana += 'ヂャ'
				case 'dyu':
					hirakana += 'ちゃ'
					katagana += 'ヂュ'
				case 'dyo':
					hirakana += 'ちゅ'
					katagana += 'ヂョ'
				case 'nya':
					hirakana += 'にゃ'
					katagana += 'ニャ'
				case 'nyu':
					hirakana += 'にゅ'
					katagana += 'ニュ'
				case 'nyo':
					hirakana += 'にょ'
					katagana += 'ニョ'
				case 'hya':
					hirakana += 'ひゃ'
					katagana += 'ヒャ'
				case 'hyu':
					hirakana += 'ひゅ'
					katagana += 'ヒュ'
				case 'hyo':
					hirakana += 'ひょ'
					katagana += 'ヒョ'
				case 'bya':
					hirakana += 'びゃ'
					katagana += 'ビャ'
				case 'byu':
					hirakana += 'びゅ'
					katagana += 'ビュ'
				case 'byo':
					hirakana += 'びょ'
					katagana += 'ビョ'
				case 'pya':
					hirakana += 'ぴゃ'
					katagana += 'ピャ'
				case 'pyu':
					hirakana += 'ぴゅ'
					katagana += 'ピュ'
				case 'pyo':
					hirakana += 'ぴょ'
					katagana += 'ピョ'
				case 'mya':
					hirakana += 'みゃ'
					katagana += 'ミャ'
				case 'myu':
					hirakana += 'みゅ'
					katagana += 'ミュ'
				case 'myo':
					hirakana += 'みょ'
					katagana += 'ミョ'
				case 'rya':
					hirakana += 'りゃ'
					katagana += 'リャ'
				case 'ryu':
					hirakana += 'りゅ'
					katagana += 'リュ'
				case 'ryo':
					hirakana += 'りょ'
					katagana += 'リョ'
				case 'va':
					hirakana += 'ヴぁ'
					katagana += 'ヴァ'
				case 'vi':
					hirakana += 'ヴぃ'
					katagana += 'ヴィ'
				case 'vu':
					hirakana += 'ヴ'
					katagana += 'ヴ'
				case 've':
					hirakana += 'ヴぇ'
					katagana += 'ヴェ'
				case 'vo':
					hirakana += 'ヴぉ'
					katagana += 'ヴォ'
				case 'thi':
					hirakana += 'てぃ'
					katagana += 'ティ'
				case 'dhi':
					hirakana += 'でぃ'
					katagana += 'ディ'
				case 'dyi':
					hirakana += 'でぃ'
					katagana += 'ディ'
				case 'ryi':
					hirakana += 'りぃ'
					katagana += 'リィ'
				case 'la':
					hirakana += 'ぁ'
					katagana += 'ァ'
				case 'li':
					hirakana += 'ぃ'
					katagana += 'ィ'
				case 'lu':
					hirakana += 'ぅ'
					katagana += 'ゥ'
				case 'le':
					hirakana += 'ぇ'
					katagana += 'ェ'
				case 'lo':
					hirakana += 'ぉ'
					katagana += 'ォ'
				case 'xa':
					hirakana += 'ぁ'
					katagana += 'ァ'
				case 'xi':
					hirakana += 'ぃ'
					katagana += 'ィ'
				case 'xu':
					hirakana += 'ぅ'
					katagana += 'ゥ'
				case 'xe':
					hirakana += 'ぇ'
					katagana += 'ェ'
				case 'xo':
					hirakana += 'ぉ'
					katagana += 'ォ'
			stk = ""
		elif i == '-':
			hirakana += '-'
			katagana += '-'
		elif i in ['w','r','t','y','p','s','d','f','g','h','j','k','z','c','v','b','n','m','W','R','T','Y','P','S','D','F','G','H','J','K','Z','C','V','B','N','M','L','X','l','x']:
			if len(stk) == 0:
				stk += i
			else:
				if stk[-1] in ['n','N']:
					hirakana += 'ん'
					katagana += 'ン'
					stk = ""
					stk += i
				elif stk[-1] == i:
					hirakana += 'っ'
					katagana += 'ッ'
					stk = ""
					stk += i
				else:
					hirakana += stk
					katagana += stk
					stk = ""
					stk += i
		elif i == ' ':
			if len(stk) > 0:
				if stk[-1] in ['n','N']:
					hirakana += 'ん'
					katagana += 'ン'
				else:
					hirakana += stk
					katagana += stk
				stk = ""
		elif i == '\n':
			if len(stk) > 0:
				if stk[-1] in ['n','N']:
					hirakana += 'ん'
					katagana += 'ン'
				else:
					hirakana += stk
					katagana += stk
				stk = ""
		else:
			hirakana += stk
			katagana += stk
			hirakana += i
			katagana += i
			stk = ""
	if len(stk) > 0:
		if stk[-1] in ['n','N']:
			hirakana += 'ん'
			katagana += 'ン'
			stk = ""
		else:
			hirakana += stk
			katagana += stk
	output = []
	output.append(hirakana)
	output.append(katagana)
	return output