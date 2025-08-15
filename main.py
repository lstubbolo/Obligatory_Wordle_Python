import os
import functools

# Global variables
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

STD_CONSOLE_WIDTH = 40

root_word = '-----'

all_permutations = []

letters_eliminated = []

# updated
letters_added = dict()

word_list = ['aback', 'abase', 'abate', 'abbey', 'abbot', 'abhor', 'abide', 'abled', 'abode', 'abort', 'about', 'above',
             'abuse', 'abyss', 'acorn', 'acrid', 'actor', 'acute', 'adage', 'adapt', 'adept', 'admin', 'admit', 'adobe',
             'adopt', 'adore', 'adorn', 'adult', 'affix', 'afire', 'afoot', 'afoul', 'after', 'again', 'agape', 'agate',
             'agent', 'agile', 'aging', 'aglow', 'agony', 'agree', 'ahead', 'aider', 'aisle', 'alarm', 'album', 'alert',
             'algae', 'alibi', 'alien', 'align', 'alike', 'alive', 'allay', 'alley', 'allot', 'allow', 'alloy', 'aloft',
             'alone', 'along', 'aloof', 'aloud', 'alpha', 'altar', 'alter', 'amass', 'amaze', 'amber', 'amble', 'amend',
             'amiss', 'amity', 'among', 'ample', 'amply', 'amuse', 'angel', 'anger', 'angle', 'angry', 'angst', 'anime',
             'ankle', 'annex', 'annoy', 'annul', 'anode', 'antic', 'anvil', 'aorta', 'apart', 'aphid', 'aping', 'apnea',
             'apple', 'apply', 'apron', 'aptly', 'arbor', 'ardor', 'arena', 'argue', 'arise', 'armor', 'aroma', 'arose',
             'array', 'arrow', 'arson', 'artsy', 'ascot', 'ashen', 'aside', 'askew', 'assay', 'asset', 'atoll', 'atone',
             'attic', 'audio', 'audit', 'augur', 'aunty', 'avail', 'avert', 'avian', 'avoid', 'await', 'awake', 'award',
             'aware', 'awash', 'awful', 'awoke', 'axial', 'axiom', 'axion', 'azure', 'bacon', 'badge', 'badly', 'bagel',
             'baggy', 'baker', 'baler', 'balmy', 'banal', 'banjo', 'barge', 'baron', 'basal', 'basic', 'basil', 'basin',
             'basis', 'baste', 'batch', 'bathe', 'baton', 'batty', 'bawdy', 'bayou', 'beach', 'beady', 'beard', 'beast',
             'beech', 'beefy', 'befit', 'began', 'begat', 'beget', 'begin', 'begun', 'being', 'belch', 'belie', 'belle',
             'belly', 'below', 'bench', 'beret', 'berry', 'berth', 'beset', 'betel', 'bevel', 'bezel', 'bible', 'bicep',
             'biddy', 'bigot', 'bilge', 'billy', 'binge', 'bingo', 'biome', 'birch', 'birth', 'bison', 'bitty', 'black',
             'blade', 'blame', 'bland', 'blank', 'blare', 'blast', 'blaze', 'bleak', 'bleat', 'bleed', 'bleep', 'blend',
             'bless', 'blimp', 'blind', 'blink', 'bliss', 'blitz', 'bloat', 'block', 'bloke', 'blond', 'blood', 'bloom',
             'blown', 'bluer', 'bluff', 'blunt', 'blurb', 'blurt', 'blush', 'board', 'boast', 'bobby', 'boney', 'bongo',
             'bonus', 'booby', 'boost', 'booth', 'booty', 'booze', 'boozy', 'borax', 'borne', 'bosom', 'bossy', 'botch',
             'bough', 'boule', 'bound', 'bowel', 'boxer', 'brace', 'braid', 'brain', 'brake', 'brand', 'brash', 'brass',
             'brave', 'bravo', 'brawl', 'brawn', 'bread', 'break', 'breed', 'briar', 'bribe', 'brick', 'bride', 'brief',
             'brine', 'bring', 'brink', 'briny', 'brisk', 'broad', 'broil', 'broke', 'brood', 'brook', 'broom', 'broth',
             'brown', 'brunt', 'brush', 'brute', 'buddy', 'budge', 'buggy', 'bugle', 'build', 'built', 'bulge', 'bulky',
             'bully', 'bunch', 'bunny', 'burly', 'burnt', 'burst', 'bused', 'bushy', 'butch', 'butte', 'buxom', 'buyer',
             'bylaw', 'cabal', 'cabby', 'cabin', 'cable', 'cacao', 'cache', 'cacti', 'caddy', 'cadet', 'cagey', 'cairn',
             'camel', 'cameo', 'canal', 'candy', 'canny', 'canoe', 'canon', 'caper', 'caput', 'carat', 'cargo', 'carol',
             'carry', 'carve', 'caste', 'catch', 'cater', 'catty', 'caulk', 'cause', 'cavil', 'cease', 'cedar', 'cello',
             'chafe', 'chaff', 'chain', 'chair', 'chalk', 'champ', 'chant', 'chaos', 'chard', 'charm', 'chart', 'chase',
             'chasm', 'cheap', 'cheat', 'check', 'cheek', 'cheer', 'chess', 'chest', 'chick', 'chide', 'chief', 'child',
             'chili', 'chill', 'chime', 'china', 'chirp', 'chock', 'choir', 'choke', 'chord', 'chore', 'chose', 'chuck',
             'chump', 'chunk', 'churn', 'chute', 'cider', 'cigar', 'cinch', 'circa', 'civic', 'civil', 'clack', 'claim',
             'clamp', 'clang', 'clank', 'clash', 'clasp', 'class', 'clean', 'clear', 'cleat', 'cleft', 'clerk', 'click',
             'cliff', 'climb', 'cling', 'clink', 'cloak', 'clock', 'clone', 'close', 'cloth', 'cloud', 'clout', 'clove',
             'clown', 'cluck', 'clued', 'clump', 'clung', 'coach', 'coast', 'cobra', 'cocoa', 'colon', 'color', 'comet',
             'comfy', 'comic', 'comma', 'conch', 'condo', 'conic', 'copse', 'coral', 'corer', 'corny', 'couch', 'cough',
             'could', 'count', 'coupe', 'court', 'coven', 'cover', 'covet', 'covey', 'cower', 'coyly', 'crack', 'craft',
             'cramp', 'crane', 'crank', 'crash', 'crass', 'crate', 'crave', 'crawl', 'craze', 'crazy', 'creak', 'cream',
             'credo', 'creed', 'creek', 'creep', 'creme', 'crepe', 'crept', 'cress', 'crest', 'crick', 'cried', 'crier',
             'crime', 'crimp', 'crisp', 'croak', 'crock', 'crone', 'crony', 'crook', 'cross', 'croup', 'crowd', 'crown',
             'crude', 'cruel', 'crumb', 'crump', 'crush', 'crust', 'crypt', 'cubic', 'cumin', 'curio', 'curly', 'curry',
             'curse', 'curve', 'curvy', 'cutie', 'cyber', 'cycle', 'cynic', 'daddy', 'daily', 'dairy', 'daisy', 'dally',
             'dance', 'dandy', 'datum', 'daunt', 'dealt', 'death', 'debar', 'debit', 'debug', 'debut', 'decal', 'decay',
             'decor', 'decoy', 'decry', 'defer', 'deign', 'deity', 'delay', 'delta', 'delve', 'demon', 'demur', 'denim',
             'dense', 'depot', 'depth', 'derby', 'deter', 'detox', 'deuce', 'devil', 'diary', 'dicey', 'digit', 'dilly',
             'dimly', 'diner', 'dingo', 'dingy', 'diode', 'dirge', 'dirty', 'disco', 'ditch', 'ditto', 'ditty', 'diver',
             'dizzy', 'dodge', 'dodgy', 'dogma', 'doing', 'dolly', 'donor', 'donut', 'dopey', 'doubt', 'dough', 'dowdy',
             'dowel', 'downy', 'dowry', 'dozen', 'draft', 'drain', 'drake', 'drama', 'drank', 'drape', 'drawl', 'drawn',
             'dread', 'dream', 'dress', 'dried', 'drier', 'drift', 'drill', 'drink', 'drive', 'droit', 'droll', 'drone',
             'drool', 'droop', 'dross', 'drove', 'drown', 'druid', 'drunk', 'dryer', 'dryly', 'duchy', 'dully', 'dummy',
             'dumpy', 'dunce', 'dusky', 'dusty', 'dutch', 'duvet', 'dwarf', 'dwell', 'dwelt', 'dying', 'eager', 'eagle',
             'early', 'earth', 'easel', 'eaten', 'eater', 'ebony', 'eclat', 'edict', 'edify', 'eerie', 'egret', 'eight',
             'eject', 'eking', 'elate', 'elbow', 'elder', 'elect', 'elegy', 'elfin', 'elide', 'elite', 'elope', 'elude',
             'email', 'embed', 'ember', 'emcee', 'empty', 'enact', 'endow', 'enema', 'enemy', 'enjoy', 'ennui', 'ensue',
             'enter', 'entry', 'envoy', 'epoch', 'epoxy', 'equal', 'equip', 'erase', 'erect', 'erode', 'error', 'erupt',
             'essay', 'ester', 'ether', 'ethic', 'ethos', 'etude', 'evade', 'event', 'every', 'evict', 'evoke', 'exact',
             'exalt', 'excel', 'exert', 'exile', 'exist', 'expel', 'extol', 'extra', 'exult', 'eying', 'fable', 'facet',
             'faint', 'fairy', 'faith', 'false', 'fancy', 'fanny', 'farce', 'fatal', 'fatty', 'fault', 'fauna', 'favor',
             'feast', 'fecal', 'feign', 'fella', 'felon', 'femme', 'femur', 'fence', 'feral', 'ferry', 'fetal', 'fetch',
             'fetid', 'fetus', 'fever', 'fewer', 'fiber', 'ficus', 'field', 'fiend', 'fiery', 'fifth', 'fifty', 'fight',
             'filer', 'filet', 'filly', 'filmy', 'filth', 'final', 'finch', 'finer', 'first', 'fishy', 'fixer', 'fizzy',
             'fjord', 'flack', 'flail', 'flair', 'flake', 'flaky', 'flame', 'flank', 'flare', 'flash', 'flask', 'fleck',
             'fleet', 'flesh', 'flick', 'flier', 'fling', 'flint', 'flirt', 'float', 'flock', 'flood', 'floor', 'flora',
             'floss', 'flour', 'flout', 'flown', 'fluff', 'fluid', 'fluke', 'flume', 'flung', 'flunk', 'flush', 'flute',
             'flyer', 'foamy', 'focal', 'focus', 'foggy', 'foist', 'folio', 'folly', 'foray', 'force', 'forge', 'forgo',
             'forte', 'forth', 'forty', 'forum', 'found', 'foyer', 'frail', 'frame', 'frank', 'fraud', 'freak', 'freed',
             'freer', 'fresh', 'friar', 'fried', 'frill', 'frisk', 'fritz', 'frock', 'frond', 'front', 'frost', 'froth',
             'frown', 'froze', 'fruit', 'fudge', 'fugue', 'fully', 'fungi', 'funky', 'funny', 'furor', 'furry', 'fussy',
             'fuzzy', 'gaffe', 'gaily', 'gamer', 'gamma', 'gamut', 'gassy', 'gaudy', 'gauge', 'gaunt', 'gauze', 'gavel',
             'gawky', 'gayer', 'gayly', 'gazer', 'gecko', 'geeky', 'geese', 'genie', 'genre', 'ghost', 'ghoul', 'giant',
             'giddy', 'gipsy', 'girly', 'girth', 'given', 'giver', 'glade', 'gland', 'glare', 'glass', 'glaze', 'gleam',
             'glean', 'glide', 'glint', 'gloat', 'globe', 'gloom', 'glory', 'gloss', 'glove', 'glyph', 'gnash', 'gnome',
             'godly', 'going', 'golem', 'golly', 'gonad', 'goner', 'goody', 'gooey', 'goofy', 'goose', 'gorge', 'gouge',
             'gourd', 'grace', 'grade', 'graft', 'grail', 'grain', 'grand', 'grant', 'grape', 'graph', 'grasp', 'grass',
             'grate', 'grave', 'gravy', 'graze', 'great', 'greed', 'green', 'greet', 'grief', 'grill', 'grime', 'grimy',
             'grind', 'gripe', 'groan', 'groin', 'groom', 'grope', 'gross', 'group', 'grout', 'grove', 'growl', 'grown',
             'gruel', 'gruff', 'grunt', 'guard', 'guava', 'guess', 'guest', 'guide', 'guild', 'guile', 'guilt', 'guise',
             'gulch', 'gully', 'gumbo', 'gummy', 'guppy', 'gusto', 'gusty', 'gypsy', 'habit', 'hairy', 'halve', 'handy',
             'happy', 'hardy', 'harem', 'harpy', 'harry', 'harsh', 'haste', 'hasty', 'hatch', 'hater', 'haunt', 'haute',
             'haven', 'havoc', 'hazel', 'heady', 'heard', 'heart', 'heath', 'heave', 'heavy', 'hedge', 'hefty', 'heist',
             'helix', 'hello', 'hence', 'heron', 'hilly', 'hinge', 'hippo', 'hippy', 'hitch', 'hoard', 'hobby', 'hoist',
             'holly', 'homer', 'honey', 'honor', 'horde', 'horny', 'horse', 'hotel', 'hotly', 'hound', 'house', 'hovel',
             'hover', 'howdy', 'human', 'humid', 'humor', 'humph', 'humus', 'hunch', 'hunky', 'hurry', 'husky', 'hussy',
             'hutch', 'hydro', 'hyena', 'hymen', 'hyper', 'icily', 'icing', 'ideal', 'idiom', 'idiot', 'idler', 'idyll',
             'igloo', 'iliac', 'image', 'imbue', 'impel', 'imply', 'inane', 'inbox', 'incur', 'index', 'inept', 'inert',
             'infer', 'ingot', 'inlay', 'inlet', 'inner', 'input', 'inter', 'intro', 'ionic', 'irate', 'irony', 'islet',
             'issue', 'itchy', 'ivory', 'jaunt', 'jazzy', 'jelly', 'jerky', 'jetty', 'jewel', 'jiffy', 'joint', 'joist',
             'joker', 'jolly', 'joust', 'judge', 'juice', 'juicy', 'jumbo', 'jumpy', 'junta', 'junto', 'juror', 'kappa',
             'karma', 'kayak', 'kebab', 'khaki', 'kinky', 'kiosk', 'kitty', 'knack', 'knave', 'knead', 'kneed', 'kneel',
             'knelt', 'knife', 'knock', 'knoll', 'known', 'koala', 'krill', 'label', 'labor', 'laden', 'ladle', 'lager',
             'lance', 'lanky', 'lapel', 'lapse', 'large', 'larva', 'lasso', 'latch', 'later', 'lathe', 'latte', 'laugh',
             'layer', 'leach', 'leafy', 'leaky', 'leant', 'leapt', 'learn', 'lease', 'leash', 'least', 'leave', 'ledge',
             'leech', 'leery', 'lefty', 'legal', 'leggy', 'lemon', 'lemur', 'leper', 'level', 'lever', 'libel', 'liege',
             'light', 'liken', 'lilac', 'limbo', 'limit', 'linen', 'liner', 'lingo', 'lipid', 'lithe', 'liver', 'livid',
             'llama', 'loamy', 'loath', 'lobby', 'local', 'locus', 'lodge', 'lofty', 'logic', 'login', 'loopy', 'loose',
             'lorry', 'loser', 'louse', 'lousy', 'lover', 'lower', 'lowly', 'loyal', 'lucid', 'lucky', 'lumen', 'lumpy',
             'lunar', 'lunch', 'lunge', 'lupus', 'lurch', 'lurid', 'lusty', 'lying', 'lymph', 'lyric', 'macaw', 'macho',
             'macro', 'madam', 'madly', 'mafia', 'magic', 'magma', 'maize', 'major', 'maker', 'mambo', 'mamma', 'mammy',
             'manga', 'mange', 'mango', 'mangy', 'mania', 'manic', 'manly', 'manor', 'maple', 'march', 'marry', 'marsh',
             'mason', 'masse', 'match', 'matey', 'mauve', 'maxim', 'maybe', 'mayor', 'mealy', 'meant', 'meaty', 'mecca',
             'medal', 'media', 'medic', 'melee', 'melon', 'mercy', 'merge', 'merit', 'merry', 'metal', 'meter', 'metro',
             'micro', 'midge', 'midst', 'might', 'milky', 'mimic', 'mince', 'miner', 'minim', 'minor', 'minty', 'minus',
             'mirth', 'miser', 'missy', 'mocha', 'modal', 'model', 'modem', 'mogul', 'moist', 'molar', 'moldy', 'money',
             'month', 'moody', 'moose', 'moral', 'moron', 'morph', 'mossy', 'motel', 'motif', 'motor', 'motto', 'moult',
             'mound', 'mount', 'mourn', 'mouse', 'mouth', 'mover', 'movie', 'mower', 'mucky', 'mucus', 'muddy', 'mulch',
             'mummy', 'munch', 'mural', 'murky', 'mushy', 'music', 'musky', 'musty', 'myrrh', 'nadir', 'naive', 'nanny',
             'nasal', 'nasty', 'natal', 'naval', 'navel', 'needy', 'neigh', 'nerdy', 'nerve', 'never', 'newer', 'newly',
             'nicer', 'niche', 'niece', 'night', 'ninja', 'ninny', 'ninth', 'noble', 'nobly', 'noise', 'noisy', 'nomad',
             'noose', 'north', 'nosey', 'notch', 'novel', 'nudge', 'nurse', 'nutty', 'nylon', 'nymph', 'oaken', 'obese',
             'occur', 'ocean', 'octal', 'octet', 'odder', 'oddly', 'offal', 'offer', 'often', 'olden', 'older', 'olive',
             'ombre', 'omega', 'onion', 'onset', 'opera', 'opine', 'opium', 'optic', 'orbit', 'order', 'organ', 'other',
             'otter', 'ought', 'ounce', 'outdo', 'outer', 'outgo', 'ovary', 'ovate', 'overt', 'ovine', 'ovoid', 'owing',
             'owner', 'oxide', 'ozone', 'paddy', 'pagan', 'paint', 'paler', 'palsy', 'panel', 'panic', 'pansy', 'papal',
             'paper', 'parer', 'parka', 'parry', 'parse', 'party', 'pasta', 'paste', 'pasty', 'patch', 'patio', 'patsy',
             'patty', 'pause', 'payee', 'payer', 'peace', 'peach', 'pearl', 'pecan', 'pedal', 'penal', 'pence', 'penne',
             'penny', 'perch', 'peril', 'perky', 'pesky', 'pesto', 'petal', 'petty', 'phase', 'phone', 'phony', 'photo',
             'piano', 'picky', 'piece', 'piety', 'piggy', 'pilot', 'pinch', 'piney', 'pinky', 'pinto', 'piper', 'pique',
             'pitch', 'pithy', 'pivot', 'pixel', 'pixie', 'pizza', 'place', 'plaid', 'plain', 'plait', 'plane', 'plank',
             'plant', 'plate', 'plaza', 'plead', 'pleat', 'plied', 'plier', 'pluck', 'plumb', 'plume', 'plump', 'plunk',
             'plush', 'poesy', 'point', 'poise', 'poker', 'polar', 'polka', 'polyp', 'pooch', 'poppy', 'porch', 'poser',
             'posit', 'posse', 'pouch', 'pound', 'pouty', 'power', 'prank', 'prawn', 'preen', 'press', 'price', 'prick',
             'pride', 'pried', 'prime', 'primo', 'print', 'prior', 'prism', 'privy', 'prize', 'probe', 'prone', 'prong',
             'proof', 'prose', 'proud', 'prove', 'prowl', 'proxy', 'prude', 'prune', 'psalm', 'pubic', 'pudgy', 'puffy',
             'pulpy', 'pulse', 'punch', 'pupil', 'puppy', 'puree', 'purer', 'purge', 'purse', 'pushy', 'putty', 'pygmy',
             'quack', 'quail', 'quake', 'qualm', 'quark', 'quart', 'quash', 'quasi', 'queen', 'queer', 'quell', 'query',
             'quest', 'queue', 'quick', 'quiet', 'quill', 'quilt', 'quirk', 'quite', 'quota', 'quote', 'quoth', 'rabbi',
             'rabid', 'racer', 'radar', 'radii', 'radio', 'rainy', 'raise', 'rajah', 'rally', 'ralph', 'ramen', 'ranch',
             'randy', 'range', 'rapid', 'rarer', 'raspy', 'ratio', 'ratty', 'raven', 'rayon', 'razor', 'reach', 'react',
             'ready', 'realm', 'rearm', 'rebar', 'rebel', 'rebus', 'rebut', 'recap', 'recur', 'recut', 'reedy', 'refer',
             'refit', 'regal', 'rehab', 'reign', 'relax', 'relay', 'relic', 'remit', 'renal', 'renew', 'repay', 'repel',
             'reply', 'rerun', 'reset', 'resin', 'retch', 'retro', 'retry', 'reuse', 'revel', 'revue', 'rhino', 'rhyme',
             'rider', 'ridge', 'rifle', 'right', 'rigid', 'rigor', 'rinse', 'ripen', 'riper', 'risen', 'riser', 'risky',
             'rival', 'river', 'rivet', 'roach', 'roast', 'robin', 'robot', 'rocky', 'rodeo', 'roger', 'rogue', 'roomy',
             'roost', 'rotor', 'rouge', 'rough', 'round', 'rouse', 'route', 'rover', 'rowdy', 'rower', 'royal', 'ruddy',
             'ruder', 'rugby', 'ruler', 'rumba', 'rumor', 'rupee', 'rural', 'rusty', 'sadly', 'safer', 'saint', 'salad',
             'sally', 'salon', 'salsa', 'salty', 'salve', 'salvo', 'sandy', 'saner', 'sappy', 'sassy', 'satin', 'satyr',
             'sauce', 'saucy', 'sauna', 'saute', 'savor', 'savoy', 'savvy', 'scald', 'scale', 'scalp', 'scaly', 'scamp',
             'scant', 'scare', 'scarf', 'scary', 'scene', 'scent', 'scion', 'scoff', 'scold', 'scone', 'scoop', 'scope',
             'score', 'scorn', 'scour', 'scout', 'scowl', 'scram', 'scrap', 'scree', 'screw', 'scrub', 'scrum', 'scuba',
             'sedan', 'seedy', 'segue', 'seize', 'semen', 'sense', 'sepia', 'serif', 'serum', 'serve', 'setup', 'seven',
             'sever', 'sewer', 'shack', 'shade', 'shady', 'shaft', 'shake', 'shaky', 'shale', 'shall', 'shalt', 'shame',
             'shank', 'shape', 'shard', 'share', 'shark', 'sharp', 'shave', 'shawl', 'shear', 'sheen', 'sheep', 'sheer',
             'sheet', 'sheik', 'shelf', 'shell', 'shied', 'shift', 'shine', 'shiny', 'shire', 'shirk', 'shirt', 'shoal',
             'shock', 'shone', 'shook', 'shoot', 'shore', 'shorn', 'short', 'shout', 'shove', 'shown', 'showy', 'shrew',
             'shrub', 'shrug', 'shuck', 'shunt', 'shush', 'shyly', 'siege', 'sieve', 'sight', 'sigma', 'silky', 'silly',
             'since', 'sinew', 'singe', 'siren', 'sissy', 'sixth', 'sixty', 'skate', 'skier', 'skiff', 'skill', 'skimp',
             'skirt', 'skulk', 'skull', 'skunk', 'slack', 'slain', 'slang', 'slant', 'slash', 'slate', 'sleek', 'sleep',
             'sleet', 'slept', 'slice', 'slick', 'slide', 'slime', 'slimy', 'sling', 'slink', 'sloop', 'slope', 'slosh',
             'sloth', 'slump', 'slung', 'slunk', 'slurp', 'slush', 'slyly', 'smack', 'small', 'smart', 'smash', 'smear',
             'smell', 'smelt', 'smile', 'smirk', 'smite', 'smith', 'smock', 'smoke', 'smoky', 'smote', 'snack', 'snail',
             'snake', 'snaky', 'snare', 'snarl', 'sneak', 'sneer', 'snide', 'sniff', 'snipe', 'snoop', 'snore', 'snort',
             'snout', 'snowy', 'snuck', 'snuff', 'soapy', 'sober', 'soggy', 'solar', 'solid', 'solve', 'sonar', 'sonic',
             'sooth', 'sooty', 'sorry', 'sound', 'south', 'sower', 'space', 'spade', 'spank', 'spare', 'spark', 'spasm',
             'spawn', 'speak', 'spear', 'speck', 'speed', 'spell', 'spelt', 'spend', 'spent', 'sperm', 'spice', 'spicy',
             'spied', 'spiel', 'spike', 'spiky', 'spill', 'spilt', 'spine', 'spiny', 'spire', 'spite', 'splat', 'split',
             'spoil', 'spoke', 'spoof', 'spook', 'spool', 'spoon', 'spore', 'sport', 'spout', 'spray', 'spree', 'sprig',
             'spunk', 'spurn', 'spurt', 'squad', 'squat', 'squib', 'stack', 'staff', 'stage', 'staid', 'stain', 'stair',
             'stake', 'stale', 'stalk', 'stall', 'stamp', 'stand', 'stank', 'stare', 'stark', 'start', 'stash', 'state',
             'stave', 'stead', 'steak', 'steal', 'steam', 'steed', 'steel', 'steep', 'steer', 'stein', 'stern', 'stick',
             'stiff', 'still', 'stilt', 'sting', 'stink', 'stint', 'stock', 'stoic', 'stoke', 'stole', 'stomp', 'stone',
             'stony', 'stood', 'stool', 'stoop', 'store', 'stork', 'storm', 'story', 'stout', 'stove', 'strap', 'straw',
             'stray', 'strip', 'strut', 'stuck', 'study', 'stuff', 'stump', 'stung', 'stunk', 'stunt', 'style', 'suave',
             'sugar', 'suing', 'suite', 'sulky', 'sully', 'sumac', 'sunny', 'super', 'surer', 'surge', 'surly', 'sushi',
             'swami', 'swamp', 'swarm', 'swash', 'swath', 'swear', 'sweat', 'sweep', 'sweet', 'swell', 'swept', 'swift',
             'swill', 'swine', 'swing', 'swirl', 'swish', 'swoon', 'swoop', 'sword', 'swore', 'sworn', 'swung', 'synod',
             'syrup', 'tabby', 'table', 'taboo', 'tacit', 'tacky', 'taffy', 'taint', 'taken', 'taker', 'tally', 'talon',
             'tamer', 'tango', 'tangy', 'taper', 'tapir', 'tardy', 'tarot', 'taste', 'tasty', 'tatty', 'taunt', 'tawny',
             'teach', 'teary', 'tease', 'teddy', 'teeth', 'tempo', 'tenet', 'tenor', 'tense', 'tenth', 'tepee', 'tepid',
             'terra', 'terse', 'testy', 'thank', 'theft', 'their', 'theme', 'there', 'these', 'theta', 'thick', 'thief',
             'thigh', 'thing', 'think', 'third', 'thong', 'thorn', 'those', 'three', 'threw', 'throb', 'throw', 'thrum',
             'thumb', 'thump', 'thyme', 'tiara', 'tibia', 'tidal', 'tiger', 'tight', 'tilde', 'timer', 'timid', 'tipsy',
             'titan', 'tithe', 'title', 'toast', 'today', 'toddy', 'token', 'tonal', 'tonga', 'tonic', 'tooth', 'topaz',
             'topic', 'torch', 'torso', 'torus', 'total', 'totem', 'touch', 'tough', 'towel', 'tower', 'toxic', 'toxin',
             'trace', 'track', 'tract', 'trade', 'trail', 'train', 'trait', 'tramp', 'trash', 'trawl', 'tread', 'treat',
             'trend', 'triad', 'trial', 'tribe', 'trice', 'trick', 'tried', 'tripe', 'trite', 'troll', 'troop', 'trope',
             'trout', 'trove', 'truce', 'truck', 'truer', 'truly', 'trump', 'trunk', 'truss', 'trust', 'truth', 'tryst',
             'tubal', 'tuber', 'tulip', 'tulle', 'tumor', 'tunic', 'turbo', 'tutor', 'twang', 'tweak', 'tweed', 'tweet',
             'twice', 'twine', 'twirl', 'twist', 'twixt', 'tying', 'udder', 'ulcer', 'ultra', 'umbra', 'uncle', 'uncut',
             'under', 'undid', 'undue', 'unfed', 'unfit', 'unify', 'union', 'unite', 'unity', 'unlit', 'unmet', 'unset',
             'untie', 'until', 'unwed', 'unzip', 'upper', 'upset', 'urban', 'urine', 'usage', 'usher', 'using', 'usual',
             'usurp', 'utile', 'utter', 'vague', 'valet', 'valid', 'valor', 'value', 'valve', 'vapid', 'vapor', 'vault',
             'vaunt', 'vegan', 'venom', 'venue', 'verge', 'verse', 'verso', 'verve', 'vicar', 'video', 'vigil', 'vigor',
             'villa', 'vinyl', 'viola', 'viper', 'viral', 'virus', 'visit', 'visor', 'vista', 'vital', 'vivid', 'vixen',
             'vocal', 'vodka', 'vogue', 'voice', 'voila', 'vomit', 'voter', 'vouch', 'vowel', 'vying', 'wacky', 'wafer',
             'wager', 'wagon', 'waist', 'waive', 'waltz', 'warty', 'waste', 'watch', 'water', 'waver', 'waxen', 'weary',
             'weave', 'wedge', 'weedy', 'weigh', 'weird', 'welch', 'welsh', 'whack', 'whale', 'wharf', 'wheat', 'wheel',
             'whelp', 'where', 'which', 'whiff', 'while', 'whine', 'whiny', 'whirl', 'whisk', 'white', 'whole', 'whoop',
             'whose', 'widen', 'wider', 'widow', 'width', 'wield', 'wight', 'willy', 'wimpy', 'wince', 'winch', 'windy',
             'wiser', 'wispy', 'witch', 'witty', 'woken', 'woman', 'women', 'woody', 'wooer', 'wooly', 'woozy', 'wordy',
             'world', 'worry', 'worse', 'worst', 'worth', 'would', 'wound', 'woven', 'wrack', 'wrath', 'wreak', 'wreck',
             'wrest', 'wring', 'wrist', 'write', 'wrong', 'wrote', 'wrung', 'wryly', 'yacht', 'yearn', 'yeast', 'yield',
             'young', 'youth', 'zebra', 'zesty', 'zonal']




# clears the console
def clear_console():
    os.system('cls||clear')


# builds a decorated menu string
def build_menu_header(menu_name, console_width=STD_CONSOLE_WIDTH):
    # add spaces to provided menu string
    wide_menu = ' '
    for character in menu_name:
        wide_menu += ' ' + character.upper()
        if character == ' ':
            wide_menu += ' '
    wide_menu += '  '

    if console_width < len(wide_menu):
        console_width = len(wide_menu)

    # figure out how many '*' to print on either side
    pad = int((console_width - len(wide_menu)) / 2)

    header_str = '*' * console_width + '\n'
    header_str = header_str + '*' * pad + wide_menu + '*' * pad + '\n'
    header_str = header_str + '*' * console_width + '\n'

    return header_str


# gets the current letters as a string
def added_letters_str():
    global letters_added
    return f'letters: {", ".join(letters_added.keys())}'


# prompts user for a valid selection between 1 and max value
# loops until a valid option is entered
# enter -1 to bail out
def print_menu_return_option(header_str, options):
    max_selection = len(options)

    prompt_str = f'Enter [1-{max_selection}]: '
    selection = None
    first = True

    while selection not in range(1, max_selection + 1):
        clear_console()
        # print the header
        print(header_str)

        # print the options and menu numbers
        for i, item in enumerate(options):
            print(f'{i + 1}: {item[0]}')
        print()

        if not first:
            print('Invalid Entry')

        # if a selection has value already it was invalid
        if selection == -1:
            return selection
        try:
            selection = int(input(prompt_str))
        except ValueError:
            selection = 0

        # clear_console()
        first = False

    return selection


# verifies a letter can be added to the collection
def validate_new_letter_input(letter):
    global letters_added

    # non-letter
    if not letter.isalpha():
        return False

    # more than one character
    if len(letter) != 1:
        return False

    # key already exists
    if letter in letters_added.keys():
        return False

    return True


# validates a letter to be added
# invalid if non-letter or dictionary already has it
def validate_letter_input(letter, letter_position):
    letter_position = str.upper(letter_position)

    # letter provided is non-alpha
    if letter.isalpha() == False:
        return None

    # too long
    if len(letter_position) != 5:
        print('please enter exactly 5 characters')
        return None

    # doesn't have the letter
    if letter not in letter_position:
        print('does not contain letter')
        return None

    edited = ""
    # check each character
    for char in letter_position:
        # if letter - return false if not the correct one
        if char.isalpha():
            if char != letter:
                print(f'{char} is not {letter}')
                return None
            edited += char

        # otherwise replace non-alphas with '-'
        else:
            edited += '-'

    return edited


# validates a root word
# makes uppercase, makse sure it is the correct length
# replaces all non-alpha chars with '-'
def validate_update_root_word(new_word):
    letter_position = str.upper(new_word)

    # too long
    if len(letter_position) != 5:
        print('too short / long')
        return None

    edited = ""
    # check each character
    for char in letter_position:
        # if letter - return false if not the correct one
        if char.isalpha():
            edited += char

        # otherwise replace non-alphas with '-'
        else:
            edited += '-'

    return edited


# main menu option
# menu for add / update letter positions
def letter_pos_menu():
    global letters_added

    # build header and options
    menu_header = build_menu_header("Possible Positions")

    # # build up options
    # options = build_letter_pos_options()

    # allow this menu to persist until they choose to leave
    # by returning None from each of the option functions
    selection = None

    while selection is None:
        clear_console()

        # build up options
        options = build_letter_pos_options()

        # selection is a valid int
        selection = print_menu_return_option(menu_header, options) - 1

        if selection == len(options) - 1:
            print("Returning")
            return

        # otherwise execute option function
        else:
            print(f'You selected: {options[selection][0]}')
            options[selection][1]()

            # sort the letters we've added and rebuild options just in case
            if (len(letters_added) > 0):
                letters_added = dict(sorted(letters_added.items()))
                options = build_letter_pos_options()
            selection = None


# add a new letter / position to collection
def add_letter_pos():
    global letters_added

    letter_pos = None
    first = True

    while letter_pos is None:
        clear_console()
        print(build_menu_header("Enter Letter Positions"))
        print(f'Current Letters: {", ".join(letters_added.keys())}\n')
        print('Add new position string | -1 to go back')
        print('-> Type the letter in each position it could be.')
        print('-> Type space or - for positions it can''t be.')
        print('-> Input must be exactly 5 characters long.')
        print('-> Examples: [-e-e-] or [a a a]')
        print()
        
        if not first:
            print("Invalid entry")

        letter_pos = input(' >>> ')

        # bail out if they want to go back
        if letter_pos == '-1':
            return None

        # find the letter
        letter = '*'
        for char in letter_pos:
            if char.isalpha():
                letter = char.upper()
                break

        # validate the input
        updated = validate_letter_input(letter, letter_pos)
        if updated:
            letters_added[letter] = updated
            return None

        # otherwise keep looping
        letter_pos = None
        first = False

    return None


# updates global collection of letter / position
# returns None when finished
def edit_letter_pos(letter):
    global letters_added

    menu_header = build_menu_header(f'Editing {letter}')

    selection = None
    first = True

    while selection is None:
        clear_console()

        print(menu_header)
        print(f'Current: {letters_added[letter]}')

        print('Enter New Letter Position | 0 to delete | -1 to go back')

        if not first:
            print('Too long / short / invalid')

        selection = input(' >>> ')

        if selection == '0':
            print(f'removing {letter}')
            letters_added.pop(letter)
            return None

        # bail out if they want to go back
        if selection == '-1':
            return None

        # validate the input
        updated = validate_letter_input(letter, selection)
        if updated is not None:
            print('Updated!')
            letters_added[letter] = updated
            return None

        # otherwise keep looping
        selection = None
        first = False

    return None


# helper method to rebuild letter pos options
def build_letter_pos_options():
    global letters_added
    options = [
        ('(+) New', add_letter_pos),
    ]

    for obj in letters_added:
        letter = obj[0]
        pos = letters_added[letter]

        options.append((f'Update {letter} | ({pos})', functools.partial(edit_letter_pos, letter)))

    options.append(('Main Menu', None))

    return options


# main menu option
def Print_Permutations_Menu():
    global all_permutations
    clear_console()

    menu_header = build_menu_header("All Permutations")
    print(menu_header)

    # sets all_permutations
    build_permutations()

    # prints the list of words nicely formatted
    print_permutations(all_permutations)

    print()
    print("Enter anything to go to Main Menu")
    input(' >>>>')
    return None

# main menu option
def Print_Filtered_Menu():
    global all_permutations
    clear_console()

    menu_header = build_menu_header("Filtered Permutations")
    print(menu_header)

    # sets all_permutations
    build_permutations()

    # filter the permutations
    filtered = filter_permutations_by_form(all_permutations)

    # prints the list of words nicely formatted
    print_permutations(filtered)

    print()
    print("Enter anything to go to Main Menu")
    input(' >>>>')
    return None

# main menu option
def Cheat():
    global all_permutations, letters_eliminated
    clear_console()

    menu_header = build_menu_header("You Cheater!")
    print(menu_header)

    # sets all_permutations
    build_permutations()

    # filter the permutations
    filtered = filter_permutations_by_form(all_permutations)

    # actual words
    cheating = get_possible_words(filtered)
    cheating.sort()

    print(f'Remaining Words: {len(cheating)}')
    print(f'Eliminated: {", ".join(letters_eliminated)}')
    print()

    # prints the list of words nicely formatted
    print_permutations(cheating)

    print()
    print("Enter anything to go to Main Menu")
    input(' >>>>')
    return None


# prints the list of words sorted by starting letter
def print_permutations(permutations):
    max_words = 5
    letter = ''
    word_str = ""
    count = 0
    for word in permutations:
        new_letter = word[0] != letter
        last_word = word is permutations[-1]

        word_append = f'{word} | '
        letter = word[0]

        # if we're on a new letter...
        #   ditch word string, reset counter, add current word, print letter
        if new_letter:
            # handle the first instance
            if len(word_str) > 0:
                print(word_str)
            word_str = "     | " + word_append
            count = 1
            print(letter)

            # if we are on the last word print it now
            if last_word:
                print(word_str)

            continue

        # otherwise add the word to the string
        else:
            word_str += word_append
            count += 1

        # print and reset if max is reached or last word
        if count > max_words or last_word:
            print(word_str)
            word_str = "     | "
            count = 0


# builds all all_permutations of root word and added letters
# populates all_permutations global variable
def build_permutations():
    global root_word, letters_added, all_permutations

    letters_only = letters_added.keys()

    # add root word to list to get things started
    working_list = [root_word]

    # go through each letter position
    for item in letters_added:

        # figure out the current letter
        letter = item[0]
        letter_pos = letters_added[letter]

        # go through set of current all_permutations
        for working_word in working_list:

            # go through each index in the current permutation
            for char_index in range(len(working_word)):

                # skip this index if current letter isn't present at this index
                #   or if the root word has a known letter here
                if letter_pos[char_index] == '-' or root_word[char_index] != '-':
                    continue

                # build a new word from current permutation with current letter replaced at the current index
                new_word = working_word[:char_index] + letter + working_word[char_index + 1:]

                # add the new word to the list if it is actually unique
                if working_word != new_word and new_word not in working_list:
                    working_list.append(new_word)

    # make sure each permutation has at least one of each letters
    valid_words = []
    for check_word in working_list:
        keep_word = True
        for this_letter in letters_only:
            if this_letter not in check_word:
                keep_word = False
                break

        if keep_word:
            valid_words.append(check_word)

    valid_words.sort()

    all_permutations = valid_words

    return valid_words


# check each permutation against known words
# and eliminates the impossible ones
def filter_permutations_by_form(permutations):
    global word_list, letters_eliminated

    filtered = []

    # check each permutation
    for possible in permutations:

        keep_word = False

        # check each of the real words
        for word in word_list:
            word = word.upper()
            match = True

            # skip words that contain an eliminated letter
            for letter in letters_eliminated:
                if letter in word:
                    match = False
                    break

            # move on to next word if current one has an eliminated character
            if not match:
                continue

            # compare each character between the words
            for char_index in range(len(word)):
                if possible[char_index] == '-':
                    continue

                if word[char_index] != possible[char_index]:
                    # print(f'{word}  {possible}')
                    match = False
                    break

            # if we have a pattern match stop looking for more
            if match:
                keep_word = True
                break

        # current permutation has been checked against all (or enough) real words
        if keep_word:
            # print(word)
            filtered.append(possible)

    return filtered


# takes the filtered permutations and copies all words from global list
def get_possible_words(permutations):
    global word_list, letters_eliminated

    viable = []

    for perm in permutations:
        for word in word_list:
            word = word.upper()
            add_word = True

            for letter in letters_eliminated:
                if letter in word:
                    add_word = False
                    break

            if not add_word:
                continue

            for char_index in range(len(word)):

                if (perm[char_index]) == '-':
                    continue

                if perm[char_index] != word[char_index]:
                    add_word = False
                    break

            if add_word and word not in viable:
                viable.append(word)

    filtered = []
    for word in viable:
        keep_word = True
        for pos in letters_added:
            letter = pos[0]
            if letter not in word:
                continue
            for index in range(len(word)):
                if word[index] == letter and letters_added[pos][index] == '-':
                    keep_word = False
                    break

            if not keep_word:
                break;

        if keep_word:
            filtered.append(word)

    return filtered


# main menu option
def Root_Word():
    clear_console()
    global letters_added, root_word

    # build header and options
    menu_header = build_menu_header("Enter Root Word")

    selection = None
    first = True
    while selection is None:
        clear_console()

        print(menu_header)
        print(f'Current: {root_word}')

        print('Enter New String | -1 to go back')
        if not first:
            print('Too long / short')
        selection = input(' >>> ')


        # bail out if they want to go back
        if selection == '-1':
            return None

        # validate the input - returns 
        updated = validate_update_root_word(selection)
        if updated is not None:
            print('Updated!')
            root_word = updated

            # check each letter in root_word, attempt to add / update letters_added
            for index, letter in enumerate(root_word):
                # print(f"root_letter: {letter} | index: {index} | is_alpha: {letter.isalpha()}")'

                if letter.isalpha() == False:
                    # print("Not a letter - skipping")
                    continue
                
                # update existing or add new word
                base_word = "-----"
                if letters_added.keys().__contains__(letter):
                    base_word = letters_added[letter]

                new_word = Add_Letter_To_Word_At_Index(letter, index, base_word)

                letters_added[letter] = new_word        
            
            
            return None

        # otherwise keep looping
        print('Invalid')
        selection = None
        first = False

    return None

# helper function to push a letter into a word at a specified index
def Add_Letter_To_Word_At_Index(letter, index, root_word='-----'):
    root_word = root_word[:index] + letter + root_word[index+1:]
    return root_word


def Add_Eliminated_Letters():
    clear_console()
    global letters_eliminated

    menu_header = build_menu_header("Add Eliminated Letters")

    selection = None
    while selection is None:
        clear_console()

        print(menu_header)
        print(f'Current: {", ".join(letters_eliminated)}')

        print('Enter New Letter | 0 to clear, -1 to go back')

        selection = input(' >>> ').upper()

        # bail out if they want to go back
        if selection == '-1':
            return None

        elif selection == '0':
            letters_eliminated = []
            selection = None
            continue

        # quick and dirty validation
        invalid = not selection.isalpha()
        invalid |= selection in letters_eliminated
        invalid |= len(selection) != 1
        if invalid:
            print('Invalid')
            selection = None
            continue

        letters_eliminated.append(selection.upper())
        letters_eliminated = sorted(letters_eliminated)
        selection = None

# main menu option
def Reset():
    global root_word, all_permutations, letters_added, letters_eliminated
    root_word = '-----'
    all_permutations = []
    letters_eliminated = []
    letters_added = dict()
    return None

# main menu option
def Exit_Program():
    print('Exiting')
    exit()

# prints main menu options
def main_menu():
    global root_word, letters_added, letters_eliminated

    clear_console()
    menu_header = build_menu_header("main menu")
    menu_header += f'{added_letters_str()}  |  {root_word}'
    if len(letters_eliminated) > 0:
        menu_header += f'  |  eliminated: {str.join(', ', letters_eliminated)}'
    menu_header += '\n'

    options = [
        ('Set/Update Root Word', Root_Word),
        ('Add/Update Possible Letter Positions', letter_pos_menu),
        ('Add Eliminated Letters', Add_Eliminated_Letters),
        
        ('Print All Permutations', Print_Permutations_Menu),
        ('Print Filtered By Form', Print_Filtered_Menu),
        ('Cheat (Show valid words)', Cheat),
        ('Reset', Reset), 
        ('Exit Program', Exit_Program)
    ]

    # selection is a valid int
    selection = print_menu_return_option(menu_header, options) - 1

    if (selection == len(options) - 1):
        print("Exit Selected")
        exit()

    else:
        print(f'You selected: {options[selection][0]}')
        options[selection][1]()


if __name__ == '__main__':

    while True:
        main_menu()
