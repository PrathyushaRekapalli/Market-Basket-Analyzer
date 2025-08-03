from GX import mba_main as gx

test_samples=[
    {'trans_id':'536365',
     'items_id': ['85123A',
                  '71053',
                  '84406B',
                  '84029G',
                  '84029E',
                  '22752',
                  '21730'],
      'items_ds':['WHITE HANGING HEART T-LIGHT HOLDER',
                    'WHITE METAL LANTERN',
                    'CREAM CUPID HEARTS COAT HANGER',
                    'KNITTED UNION FLAG HOT WATER BOTTLE',
                    'RED WOOLLY HOTTIE WHITE HEART.',
                    'SET 7 BABUSHKA NESTING BOXES',
                    'GLASS STAR FROSTED T-LIGHT HOLDER'],
     'customer_id':'17850',
     'country':'United Kingdom',
     'date':'12/1/2010',
     'time':'8:26:00 AM'
     },
    {'trans_id':'536366',
     'items_id': ['22633',
                  '22632'],
      'items_ds':['HAND WARMER UNION JACK',
                    'HAND WARMER RED POLKA DOT'],
     'customer_id':'17850',
     'country':'United Kingdom',
     'date':'12/1/2010',
     'time':'8:28:00 AM'
     },
    {'trans_id':'536367',
     'items_id': ['84879',
                '22745',
                '22748',
                '22749',
                '22310',
                '84969',
                '22623',
                '22622',
                '21754',
                '21755',
                '21777',
                '48187'],
      'items_ds':['ASSORTED COLOUR BIRD ORNAMENT',
                'POPPY\'S PLAYHOUSE BEDROOM ',
                'POPPY\'S PLAYHOUSE KITCHEN',
                'FELTCRAFT PRINCESS CHARLOTTE DOLL',
                'IVORY KNITTED MUG COSY ',
                'BOX OF 6 ASSORTED COLOUR TEASPOONS',
                'BOX OF VINTAGE JIGSAW BLOCKS ',
                'BOX OF VINTAGE ALPHABET BLOCKS',
                'HOME BUILDING BLOCK WORD',
                'LOVE BUILDING BLOCK WORD',
                'RECIPE BOX WITH METAL HEART',
                'DOORMAT NEW ENGLAND'],
     'customer_id':'13047',
     'country':'United Kingdom',
     'date':'12/1/2010',
     'time':'8:34:00 AM'
     },
    {'trans_id': '560571',
     'items_id': ['23296',
                    '23307',
                    '22381',
                    '20725',
                    '20726',
                    '20727',
                    '20728',
                    '22384',
                    '22382',
                    '22662',
                    '22383',
                    '23207',
                    '23209',
                    '23206',
                    '23208',
                    '22896',
                    '22895',
                    '22423',
                    '22551',
                    '21989',
                    '22613',
                    '21078',
                    '84279P',
                    '22326',
                    '21558',
                    '21559',
                    '21561',
                    '22629',
                    '22630',
                    '23293',
                    '23294',
                    '23297',
                    '23308',
                    '23295'
                    ],
     'items_ds': ['SET OF 6 TEA TIME BAKING CASES',
                    'SET OF 60 PANTRY DESIGN CAKE CASES',
                    'TOY TIDY PINK POLKADOT',
                    'LUNCH BAG RED RETROSPOT',
                    'LUNCH BAG WOODLAND',
                    'LUNCH BAG  BLACK SKULL.',
                    'LUNCH BAG CARS BLUE',
                    'LUNCH BAG PINK POLKADOT',
                    'LUNCH BAG SPACEBOY DESIGN',
                    'LUNCH BAG DOLLY GIRL DESIGN',
                    'LUNCH BAG SUKI DESIGN',
                    'LUNCH BAG ALPHABET DESIGN',
                    'LUNCH BAG DOILEY PATTERN',
                    'LUNCH BAG APPLE DESIGN',
                    'LUNCH BAG VINTAGE LEAF DESIGN',
                    'PEG BAG APPLES DESIGN',
                    'SET OF 2 TEA TOWELS APPLE AND PEARS',
                    'REGENCY CAKESTAND 3 TIER',
                    'PLASTERS IN TIN SPACEBOY',
                    'PACK OF 20 SKULL PAPER NAPKINS',
                    'PACK OF 20 SPACEBOY NAPKINS',
                    'SET/20 STRAWBERRY PAPER NAPKINS',
                    'CHERRY BLOSSOM  DECORATIVE FLASK',
                    'ROUND SNACK BOXES SET OF4 WOODLAND',
                    'SKULL LUNCH BOX WITH CUTLERY',
                    'STRAWBERRY LUNCH BOX WITH CUTLERY',
                    'DINOSAUR LUNCH BOX WITH CUTLERY',
                    'SPACEBOY LUNCH BOX',
                    'DOLLY GIRL LUNCH BOX',
                    'SET OF 12 FAIRY CAKE BAKING CASES',
                    'SET OF 6 SNACK LOAF BAKING CASES',
                    'SET 40 HEART SHAPE PETIT FOUR CASES',
                    'SET OF 60 VINTAGE LEAF CAKE CASES',
                    'SET OF 12 MINI LOAF BAKING CASES'
                    ],
     'customer_id':'17735',
     'country':'United Kingdom',
     'date':'7/19/2011',
     'time':'2:29:00 PM'
     },
    {'trans_id': '581587',
     'items_id': ['22631',
                    '22556',
                    '22555',
                    '22728',
                    '22727',
                    '22726',
                    '22730',
                    '22367',
                    '22629',
                    '23256',
                    '22613',
                    '22899',
                    '23254',
                    '23255',
                    '22138'
                    ],
     'items_ds': ['CIRCUS PARADE LUNCH BOX',
                    'PLASTERS IN TIN CIRCUS PARADE',
                    'PLASTERS IN TIN STRONGMAN',
                    'ALARM CLOCK BAKELIKE PINK',
                    'ALARM CLOCK BAKELIKE RED ',
                    'ALARM CLOCK BAKELIKE GREEN',
                    'ALARM CLOCK BAKELIKE IVORY',
                    'CHILDRENS APRON SPACEBOY DESIGN',
                    'SPACEBOY LUNCH BOX ',
                    'CHILDRENS CUTLERY SPACEBOY ',
                    'PACK OF 20 SPACEBOY NAPKINS',
                    'CHILDREN\'S APRON DOLLY GIRL',
                    'CHILDRENS CUTLERY DOLLY GIRL ',
                    'CHILDRENS CUTLERY CIRCUS PARADE',
                    'BAKING SET 9 PIECE RETROSPOT'
                    ],
     'customer_id':'12680',
     'country':'France',
     'date':'12/9/2011',
     'time':'12:50:00 PM'
     },
]

def get_score(recommend_res, current_item, items_list):
    max_score = 0
    if (current_item in recommend_res):
        recommend_res.remove(current_item)
    for i in range(len(recommend_res)):
        cur_recom = recommend_res[i]
        cur_score = 0
        if(cur_recom in items_list):
            if(i == 0):
                cur_score = 5
            elif(i < 5):
                cur_score = 3
            elif(i < 10):
                cur_score = 1
            else:
                cur_score = 0
            if(cur_score > max_score):
                max_score = cur_score
    return max_score

def test_single_sample(sample):
    trans_id = sample['trans_id']
    items_id = sample['items_id']
    items_ds = sample['items_ds']
    customer_id = sample['customer_id']
    country = sample['country']
    date = sample['date']
    time = sample['time']

    scores = []
    g5_scores = []
    g6_scores = []
    for i in range(len(items_id)):
        cur_item_id = items_id[i]
        cur_item_ds = items_ds[i]
        cur_res = gx.RecommendItems(cur_item_id, customer_id, country, time, date)
        cur_score = 0
        cur_score = get_score(cur_res, cur_item_id, items_id)
        scores.append(cur_score)
    #compute average
    total_score_sum = 0
    for cur_score in scores:
        total_score_sum += cur_score
    avg_score = total_score_sum/len(scores)
    return [avg_score, scores]

def compute_performance(test_samples):
    raw_res_list = []
    avg_res_list = []
    for cur_sample in test_samples:
        cur_res = test_single_sample(cur_sample)
        raw_res_list.append(cur_res)
        avg_res_list.append(cur_res[0])
    total_score_sum = 0
    for cur_score in avg_res_list:
        total_score_sum += cur_score
    avg_score = total_score_sum / len(avg_res_list)
    return [avg_score, raw_res_list]

def test():
    group_result = compute_performance(test_samples)
    print(group_result)
    print('==========')
    for cur_res in group_result:
        print('**************')
        print(cur_res)
test()