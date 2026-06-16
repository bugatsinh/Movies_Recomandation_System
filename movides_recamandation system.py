import json
import os
class movies:
    def __init__(self):
        pass
    def add_movie(self,movie_name,movie_catogery):
        if os.path.exists('movies.json'):
            with open('movies.json','r') as f:
                content = f.read()
                mnm = json.loads(content)
        else:
            mnm = []
        dict_movie = {'movie_name':movie_name,'movie_catogery':movie_catogery,'rating':0,'watched':'no'}
        mnm.append(dict_movie)
        with open('movies.json','w') as f:
            f.write(f'{json.dumps(mnm)}')
        print('added succesfully')

    def serch_movies(self,name_forsearch):
        movies_name = name_forsearch
        a = 'emo'
        with open('movies.json','r') as f:
            content = f.read()
            nme = json.loads(content)
            for line in nme:
                if movies_name == line['movie_name']:
                    print(f'movie name: {line['movie_name']}\n gonera: {line['movie_catogery']}\n rating: {line['rating']}\n watcing_status: {line['watched']} ')
                    a = 'kimo'
            if a == 'emo':
                print('movies not found')

    def view_movie(self):
        with open('movies.json','r') as f:
            content = f.read()
            nme = json.loads(content)
            for line in nme:
                print(f'movie name: {line['movie_name']}\n gonera: {line['movie_catogery']}\n rating: {line['rating']}\n watcing_status: {line['watched']} ')

    def rating_movies(self,name_for_rating):
        name = name_for_rating
        a='emo'
        with open('movies.json','r') as f:
            content = f.read()
            nme = json.loads(content)
            i = 0
            for line in nme:
                if name == line['movie_name']:
                    try:
                        nard = int(input('Enter your rating: '))
                    except Exception as e:
                        print(f'Please write an valid intiger thee error {e} has occured')
                    if nard >= 10:
                        nme[i]['rating'] = 10
                        print('maximum rating is 10 that is what i haven updated')
                        a='kimo'
                    else:
                        nme[i]['rating'] = nard
                        print('new rating is updated')
                        a='kimo'
                    with open('movies.json','w') as f:
                            f.write(f'{json.dumps(nme)}')
                i += 1

            if a == 'emo':
                print('movie is not fount')
    def watch_movie(self,movie_name_towathc):
        name = movie_name_towathc
        a='emo'
        with open('movies.json','r') as f:
            content = f.read()
            nme = json.loads(content)
            i = 0
            for line in nme:
                if name == line['movie_name']:
                        if line['watched'] == 'no':
                            nme[i]['watched'] = 'yes'
                            with open('movies.json','w') as f:
                                f.write(f'{json.dumps(nme)}')
                                print('watched this movie now')
                            a='kimo'
                        else:
                            a='kimo'
                            print('movie is alrady watched')
                i += 1

            if a == 'emo':
                print('movie not found')

    def the_top_movies(self):
        c = 10
        with open('movies.json','r') as f:
            content = f.read()
            nme = json.loads(content)
            for i in range(10):
                for line in nme:
                    if line['rating'] == c:
                        print(f'movie name: {line['movie_name']}\n rating: {line['rating']}')
                c -= 1

mo = movies()
while True:
    conventional_input = input('''========== Movie Manager ==========
    1. Add Movie
    2. View Movies
    3. Watch Movie
    4. Rate Movie
    5. Search Movie
    6. Show Top Rated Movies
    7. Exit
    :''')
    
    if conventional_input == '1':
        mn = input('Enter the name of movie add:')
        ct = input('Enter the catogery:')
        mo.add_movie(mn,ct)
    elif conventional_input == '2':
        mo.view_movie()
    elif conventional_input == '3':
        fr = input('Enter the name of movie to watch:')
        mo.watch_movie(fr)
    elif conventional_input == '4':
        mntw = input('Enter the name of movie to rate:')
        mo.rating_movies(mntw)
    elif conventional_input == '5':
        nfs = input('Enter the name of movie to searach:')
        mo.serch_movies(nfs)
    elif conventional_input == '6':
        mo.the_top_movies()
    elif conventional_input == '7':
        break
