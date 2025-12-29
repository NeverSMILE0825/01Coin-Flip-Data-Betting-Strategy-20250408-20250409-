import random
import datetime

class CoinGame:
    def __init__(self):
        self.money_box = 1300
        self.profit_box = 0
        self.guesses_correct = []
        self.correct_guesses = 0
        self.wrong_guesses = 0
        self.max_correct_streak = 0
        self.max_wrong_streak = 0
        self.current_correct_streak = 0
        self.current_wrong_streak = 0
        self.bet_level = 1
        self.flips_history = []
        self.timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        self.log_file1 = open(f"coin_game_file1_{self.timestamp}.txt", "w")
        self.log_file2 = open(f"coin_game_file2_{self.timestamp}.txt", "w")
        
        # File 2
        self.total_profit_made = 0
        self.total_correct_guesses = 0
        self.total_incorrect_guesses = 0
        self.longest_wrong_streak = 0
        self.longest_correct_streak = 0

    def get_bet_amount(self):
        if self.bet_level == 1:
            return 25
        elif self.bet_level == 2:
            return 100
        else:
            return 400

    def count_streaks(self, seq):
        n_streaks = 1
        for i in range(1, len(seq)):
            if seq[i] != seq[i - 1]:
                n_streaks += 1
        return n_streaks

    def is_bet(self, log=False):
        # seq_5 = self.flips_history[-5:]
        # n_streaks_5 = self.count_streaks(seq_5)
        # seq_10 = self.flips_history[-10:]
        # n_streaks_10 = self.count_streaks(seq_10)
        # seq_20 = self.flips_history[-20:]
        # n_streaks_20 = self.count_streaks(seq_20)
        seq_80 = self.flips_history[-80:]
        n_streaks_80 = self.count_streaks(seq_80)
        # if n_streaks_5 > 2: return False
        # if n_streaks_10 > 3: return False
        # if n_streaks_20 > 5: return False
        if n_streaks_80 > 20: return False
        return True

    def count_statistics(self):
        # Count total True/False
        self.correct_guesses = sum(1 for x in self.guesses_correct if x)
        self.wrong_guesses = sum(1 for x in self.guesses_correct if not x)

        # Count max streaks
        current_true = current_false = 0
        for guess in self.guesses_correct:
            if guess:
                current_true += 1
                current_false = 0
                self.max_correct_streak = max(self.max_correct_streak, current_true)
            else:
                current_false += 1
                current_true = 0
                self.max_wrong_streak = max(self.max_wrong_streak, current_false)

    def write_log(self, message, end='\n'):
        # print(message, end=end)  # print to console
        self.log_file1.write(message + ("" if end == '' else '\n'))
        
    def write_log2(self, message, end='\n'):
        # print(message, end=end)  # print to console
        self.log_file2.write(message + ("" if end == '' else '\n'))

    def play(self):
        # scenario = 'THT'
        # scenario = 'TTTHT'
        # scenario = 'THTHT'
        # scenario = 'HTHTHTHT'
        # scenario = 'HHHHTHTHHTTTHTTHHTTH'
        
        # total_flips = len(scenario)
        # total_flips = int(input("Enter how many coin flips total? "))
        total_flips = 80
        table_counts = int(input("Enter how many tables do you want? "))
        # self.write_log(f"Starting game with {total_flips} flips\n")
        prediction = None

        for table_num in range(table_counts):
            
            # init
            self.money_box = 1300
            self.profit_box = 0
            self.guesses_correct = []
            self.correct_guesses = 0
            self.wrong_guesses = 0
            self.max_correct_streak = 0
            self.max_wrong_streak = 0
            self.current_correct_streak = 0
            self.current_wrong_streak = 0
            self.bet_level = 1
            self.flips_history = []
            self.flips_history_display = ''
            
            self.write_log(f"Table {table_num + 1} Data: Flip {total_flips}:")
            num_rows = 0
            # self.write_log(f"{num_rows}. ", end='')
            
            for flip_num in range(total_flips):
                # result = scenario[flip_num]
                result = random.choice(['H', 'T'])
                self.flips_history_display += result
                # self.write_log('===================================================')
                # self.write_log(f"Flip {flip_num + 1}: {self.flips_history_display}", end='\n\n')

                if prediction is not None:
                    bet_amount = self.get_bet_amount()
                    # self.write_log(f"[{bet_amount},{self.money_box},{self.profit_box}]", end='')

                    if prediction == result:
                        # self.write_log('[Correct]', end='')
                        self.guesses_correct.append(True)
                        self.money_box += bet_amount
                        # Update bet level based on wins
                        if self.money_box > 1300:
                            self.profit_box += 25
                            self.money_box = 1300
                            self.bet_level = 1
                        elif self.money_box == 1300:
                            self.bet_level = 1
                        elif self.money_box == 1200:
                            self.bet_level = 2
                        # if self.bet_level > 1:
                        #     self.bet_level -= 1
                    else:
                        if self.money_box > 0:
                            # self.write_log('[Incorrect]', end='')
                            self.guesses_correct.append(False)
                            
                            self.money_box -= bet_amount

                            # Update bet level based on losses
                            if self.money_box <= 1200 and self.bet_level == 1:
                                self.bet_level = 2
                            elif self.money_box <= 800 and self.bet_level == 2:
                                self.bet_level = 3
                            elif self.money_box <= 0 and self.bet_level == 3:
                                # self.profit_box -= 1300
                                # self.money_box += 1300
                                # self.bet_level = 1
                                self.write_log('Game Over!', end='')
                                break
                    self.is_bet(True) # log purpose only

                isBet = False
                if len(self.flips_history) == 0 or self.flips_history[-1] != result:
                    isBet = True

                self.flips_history.append(result)

                if isBet and self.is_bet():
                    prediction = 'H' if result == 'T' else 'T'
                else:
                    prediction = None

                if isBet:
                    self.write_log('')
                    num_rows += 1
                    self.write_log(f"{num_rows}. ", end='')
                self.write_log(result, end='')

            # self.write_log(f"Table {table_num + 1} Data: Flip {total_flips}: {self.flips_history_display}")
            
            self.write_log('')
            self.write_log('')
            self.write_log('b. MONEY BOX')
            if self.money_box == 1300:
                self.write_log("""Level 1 bets: $25a / $25b /$25c / $25d
Level 2 bets: $100a / $100b / $100c / $100d
Level 3 bets:: $400a / $400b""")
            if self.money_box == 1275:
                self.write_log("""Level 1 bets: $25b /$25c / $25d
Level 2 bets: $100a / $100b / $100c / $100d
Level 3 bets:: $400a / $400b""")
            if self.money_box == 1250:
                self.write_log("""Level 1 bets: $25c / $25d
Level 2 bets: $100a / $100b / $100c / $100d
Level 3 bets:: $400a / $400b""")
            if self.money_box == 1225:
                self.write_log("""Level 1 bets: $25d
Level 2 bets: $100a / $100b / $100c / $100d
Level 3 bets:: $400a / $400b""")
            if self.money_box == 1200:
                self.write_log("""Level 2 bets: $100a / $100b / $100c / $100d
Level 3 bets:: $400a / $400b""")
            if self.money_box == 1100:
                self.write_log("""Level 2 bets: $100b / $100c / $100d
Level 3 bets:: $400a / $400b""")
            if self.money_box == 1000:
                self.write_log("""Level 2 bets: $100c / $100d
Level 3 bets:: $400a / $400b""")
            if self.money_box == 900:
                self.write_log("""Level 2 bets: $100d
Level 3 bets:: $400a / $400b""")
            if self.money_box == 800:
                self.write_log("""Level 3 bets:: $400a / $400b""")
            if self.money_box == 400:
                self.write_log("""Level 3 bets:: $400b""")
                
            self.count_statistics()
            stats = f"""
Section 4: Data display
Wrong guesses: {self.wrong_guesses}
Correct guesses {self.correct_guesses}
PROFIT BOX Money Made: ${self.profit_box + self.money_box - 1300}
Most wrong guesses in a row: {self.max_wrong_streak}
Most correct guesses in a row: {self.max_correct_streak}
"""
            self.write_log(stats, end='')
            
            self.write_log('===================================================')
            
            # File 2
            self.total_profit_made += self.profit_box + self.money_box - 1300
            self.total_correct_guesses += self.correct_guesses
            self.total_incorrect_guesses += self.wrong_guesses
            self.longest_wrong_streak = max(self.longest_wrong_streak, self.max_wrong_streak)
            self.longest_correct_streak = max(self.longest_correct_streak, self.max_correct_streak)
        
        # self.count_statistics()

        # Write final statistics
#         stats = f"""
# Final Statistics:
# Wrong guesses: {self.wrong_guesses}
# Correct guesses: {self.correct_guesses}
# Profit Box Money Made: ${0 if self.money_box <= 1300 else self.money_box - 1300}
# Most wrong guesses in a row: {self.max_wrong_streak}
# Most correct guesses in a row: {self.max_correct_streak}
# Final Money Box: ${min(self.money_box, 1300)}"""
#         stats = f"""
# Final Statistics:
# Wrong guesses: {self.wrong_guesses}
# Correct guesses: {self.correct_guesses}
# Profit Box Money Made: ${self.profit_box}
# Most wrong guesses in a row: {self.max_wrong_streak}
# Most correct guesses in a row: {self.max_correct_streak}
# Final Money Box: ${min(self.money_box, 1300)}"""
#         self.write_log(stats)
        self.log_file1.close()

    def count_all_statistics(self):
        # self.log_file2 = open(f"coin_game_file2_{self.timestamp}.txt", "w")
        # self.total_profit_made += self.profit_box + self.money_box - 1300
        # self.total_correct_guesses += self.correct_guesses
        # self.total_incorrect_guesses = self.wrong_guesses
        # self.longest_wrong_streak = max(self.longest_wrong_streak, self.max_wrong_streak)
        # self.longest_correct_streak = max(self.longest_correct_streak, self.max_correct_streak)
        self.write_log2(f"total correct and incorrect guesses: {self.total_correct_guesses}, {self.total_incorrect_guesses}")
        self.write_log2(f"total profit made: {self.total_profit_made}")
        self.write_log2(f"longest_wrong_streak in a row: {self.longest_wrong_streak}")
        self.write_log2(f"longest_correct_streak in a row: {self.longest_correct_streak}")
        self.log_file2.close()

if __name__ == "__main__":
    game = CoinGame()
    game.play()
    game.count_all_statistics()