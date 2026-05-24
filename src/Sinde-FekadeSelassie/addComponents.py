import sys
from ufoLib2.objects import Component, Glyph, Font

componentMeenMap ={
  "ሆ":  "ሇ",
  "ሎ":  "ⶀ",
  "ሞ":  "ⶁ",
  "ሮ":  "ⶂ",
  "ሶ":  "ⶃ",
  "ሾ":  "ⶄ",
  "ቆ":  "ቇ",
  "ቦ":  "ⶅ",
  "ቶ":  "ⶆ",
  "ቾ":  "ⶇ",
  "ኆ":  "ኇ",
  "ኖ":  "ⶈ",
  "ኞ":  "ⶉ",
  "ኦ":  "ⶊ",
  "ኮ":  "ኯ",
  "ዎ":  "ዏ",
  "ዞ":  "ⶋ",
  "ዶ":  "ⶌ",
  "ዾ":  "ⶍ",
  "ጆ":  "ⶎ",
  "ጎ":  "ጏ",
  "ዮ":  "ዯ",
  "ጦ":  "ⶏ",
  "ጮ":  "ⶐ",
  "ጶ":  "ⶑ",
  "ፆ":  "ፇ",
  "ፖ":  "ⶒ"
}

componentBenchMap ={
  "ሸሹሺሻሼሽሾ":  "ⶠⶡⶢⶣⶤⶥⶦ",
  "ቸቹቺቻቼችቾ":  "ⶨⶩⶪⶫⶬⶭⶮ",
  "ዠዡዢዣዤዥዦ":  "ⶰⶱⶲⶳⶴⶵⶶ",
  "ዤዥዦ":  "ⶴⶵⶶ",
  "ጨጩጪጫጬጭጮ":  "ⶸⶹⶺⶻⶼⶽⶾ",
  "ቀቁቂቃቄቅቆ":  "ⷀⷁⷂⷃⷄⷅⷆ",
  "ከኩኪካኬክኮ":  "ⷈⷉⷊⷋⷌⷍⷎ",
  "ኸኹኺኻኼኽኾ":  "ⷐⷑⷒⷓⷔⷕⷖ",
  "ገጉጊጋጌግጎ":  "ⷘⷙⷚⷛⷜⷝⷞ"
}

componentAmharicTigrinyaMap ={
  "ሰሱሲሳሴስሶሷ":  "ሸሹሺሻሼሽሾሿ",
  "ቀቁቂቃቄቅቆቈቊቋቌቍ":  "ቐቑቒቓቔቕቖቘቚቛቜቝ",
  "በቡቢባቤብቦ":  "ቨቩቪቫቬቭቮ",
  "ተቱቲታቴትቶቷ": "ቸቹቺቻቼችቾቿ",
  "ነኑኒናኔንኖኗ":  "ኘኙኚኛኜኝኞኟ",
  "አ":  "ኧ",
  "ከኩኪካኬክኮኰኲኳኴኵ":  "ኸኹኺኻኼኽኾዀዂዃዄዅ",
  "ደዱዲዳዴድዶዷ":  "ጀጁጂጃጄጅጆጇ",
  "ገጉጊጋጌግጎጐጒጘጔጕ":  "ጘጙጚጛጜጝጞⶓⶔጟⶕⶖ",
  "ዘዙዚዛዜዝዞዟ":  "ዠዡዢዣዤዥዦዧ",
  "ጠጡጢጣጤጥጦጧ":  "ጨጩጪጫጬጭጮጯ",
  "ሚሪፘ": "ፙፊፚ"
}

componentOldGurageMap ={
  "መማሜም":  "ᎀᎁᎂᎃ",
  "በበቤብ":  "ᎄᎅᎆᎇ",
  "ፈፈፉፍ":  "ᎈᎉᎊᎋ",
  "ፐፐፔፕ":  "ᎌᎍᎎᎏ"
}

componentNewGurageMap ={
  "ደዱዲዳዴድዶዷ":  "ዸዹዺዻዼዽዾዿ", # not gurage
  "ሐሑሒሓሔሕሖ":  "𞟠𞟡𞟢𞟣𞟤𞟥𞟦",
  "ሐሒሔሕ":  "𞟨𞟩𞟪𞟫",
  "ሚሜ":  "𞟭𞟮",
  "ቂቄቅ":  "𞟰𞟱𞟲",
  "ቢቤ":  "𞟳𞟴",
  "ኪኬክ":  "𞟵𞟶𞟷",
  "ጊጌግ":  "𞟸𞟹𞟺",
  "ፊፌ":  "𞟻𞟼",
  "ፒፔ":  "𞟽𞟾",
  #
  # Old Gurage used by New Gurage
  #
  "መም":  "ᎀᎃ",
  "በብ":  "ᎄᎇ",
  "ፈፍ":  "ᎈᎉ",
  "ፐፕ":  "ᎌᎏ"
}

componentOmoticMap ={
  "ሱሲሳሴስሶ": "ꬁꬂꬃꬄꬅꬆ",
  "ዹዺዻዼዽዾ":  "ꬉꬊꬋꬌꬍꬎ",
  "ዙዚዛዜዝዞ":  "ꬑꬒꬓꬔꬕꬖ",
  "ጨጩጪጫጬጭጮ":  "ꬠꬡꬢꬣꬤꬥꬦ",
  "ጸጹጺጻጼጽጾ":  "ꬨꬩꬪꬫꬬꬭꬮ"
}

componentBlinMap ={
  "ገጉጊጋጌግጎ":  "ጘጙጚጛጜጝጞ",
  "ጐጒጘጔጕ":  "ⶓⶔጟⶕⶖ"
}

def findGlyph( c, f ):
	u = ord(c)
	for g in f:
		print ( "Searching: ", g.name )
		print ( "\t", u, " in ", g.unicodes )
		# glyph = f.get( g.name, None )
		if ( u in g.unicodes ):
			return g

def setComponent( f, x , y ):

	ux = "uni" + hex(ord(x))[2:].upper()
	uy = "uni" + hex(ord(y))[2:].upper()

	baseGlyph = None

	if ux in f:
	 	baseGlyph = f[ux]
	else:
	 	baseGlyph = findGlyph( x, f )

	extension = f.newGlyph( uy )
	extension.unicodes = [ ord(y) ]

	# Create a new Component object
	default = f.layers['public.default']
	left = baseGlyph.getLeftMargin( default )
	bottom = baseGlyph.getBottomMargin( default )
	comp = Component( ux, (1, 0, 0, 1, left, bottom) )

	# Append to the glyph's component list
	if( extension.components ):
		extension.components.append( comp )
	else:
		extension.components = [ comp ]


def processComponentMap( f, componentMap ):

	for bases, extensions  in componentMap.items():
		i = 0
		for base in bases:
			extension = extensions[i]
			setComponent( f , base , extension )
			i = i + 1

def main():
	f = Font.open( sys.argv[1] )
	# processComponentMap( f, componentAmharicTigrinyaMap )
	# processComponentMap( f, componentOldGurageMap )
	processComponentMap( f, componentNewGurageMap )
	processComponentMap( f, componentBlinMap )
	# processComponentMap( f, componentBenchMap )
	#
	# Do the Me'en glyphs as a separate run
	#
	# processComponentMap( f, componentOmoticMap )
	# processComponentMap( f, componentMeenMap )
	f.save()
	f.close()



if __name__ == "__main__":
    main()

