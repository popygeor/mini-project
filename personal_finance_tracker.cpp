# include <iostream>
# include <string>
# include <vector>
# include <fstream>

const std:: string RED = "\033[31m";
const std:: string GREEN = "\033[32m";
const std:: string BLUE = "\033[34m";
const std:: string RESET = "\033[0m";


struct transaction{
    std:: string type;
    double amount= 0.0;
    std:: string description;
};

struct account_balance{

    double current_money= 0.0;
    double for_savings = 0.0;
    double for_spendings = 0.0;
    int trans_numb = 0;
    std::vector <transaction> trans_history;
};

bool invalid_input(){
    if (std::cin.fail()){
        std::cin.clear();
        std::cin.ignore(1000, '\n');
        std::cout << RED << "\nThis choice does not exist, try again\n" <<RESET ;
        return true;
    }
    return false;
}

void save_data(account_balance &curr_account){
    std::ofstream out_file("data.txt");
    if (out_file.is_open()){
        out_file << curr_account.current_money << " " << curr_account.for_savings << " " << curr_account.for_spendings << " " <<curr_account.trans_numb<< "\n";

        for(int i=0; i<curr_account.trans_history.size(); i++){
            out_file << curr_account.trans_history[i].type  << " " << curr_account.trans_history[i].amount << " " << curr_account.trans_history[i].description << "\n";
        }

        out_file.close();
    }
}

void load_data(account_balance &curr_account){
    transaction temp;

    std :: ifstream in_file ("data.txt");
    if (in_file.is_open()){
        in_file >> curr_account.current_money >> curr_account.for_savings >> curr_account.for_spendings >> curr_account.trans_numb;
        while (in_file >> temp.type >> temp.amount){
            in_file.ignore();
            std :: getline (in_file, temp.description);
            curr_account.trans_history.push_back(temp);
        }
        in_file.close();
    }
}

void add_income(account_balance &curr_account) {
    double adding=0;
    transaction temp;

    std::cout << "How much money do you want to be added?\n";
    do{
        std::cin  >> adding;
        if (invalid_input() == true){
            continue;
        }

        if (adding > 0){
            break;
        }else {
            std:: cout <<RED<< "Invalid number, Add again:\n"<< RESET;
            continue;
        }
    }while(1);

    std::cout << "Set a description for the transaction\n";
    std::cin.ignore();
    std::getline(std:: cin, temp.description);

    int answer1 = 0;
    double answer2 = 0;
    double answer3 =0;

    while(1){
        std :: cout << "\nDo you want this money to be added to:\n 1.your savings wallet \n 2.your expences wallet \n 3.split it?\n\n Select 1, 2 or 3:";
        std :: cin >> answer1;
        if (invalid_input() == true){
            continue;
        }

        if(answer1 == 1 ){
            curr_account.for_savings = curr_account.for_savings + adding;
            break;
        }
        else if(answer1 == 2){
            curr_account.for_spendings = curr_account.for_spendings + adding;
            break;
        }
        else if (answer1 == 3){
            while(1){
                std :: cout << "How much do you want to add to your savings wallet?\n";
                std :: cin >> answer2;
                if (invalid_input() == true){
                    continue;
                }
                std :: cout << "How much do you want to add to your spendings wallet?\n";
                std :: cin >> answer3;
                if (invalid_input() == true){
                    continue;
                 }
                if (answer2 + answer3 != adding || answer2 <0 || answer3<0){
                    std :: cout << RED <<"Something went wrong. Repeat the procedure\n"<< RESET;
                    continue;
                }
                else {
                    break;
                }

            }
            break;
        }
        else{
            std:: cout << RED <<"\nThis option does not exist. Try again\n"<< RESET;
        }
    }
    // account update
    curr_account.for_savings = curr_account.for_savings + answer2;
    curr_account.for_spendings = curr_account.for_spendings + answer3;
    temp.amount = adding;
    temp.type = "in";
    curr_account.trans_numb++;
    curr_account.current_money = curr_account.current_money + adding;
    curr_account.trans_history.push_back(temp);

}

void add_expense(account_balance &curr_account){
     double expense;
     transaction temp;

    std::cout << "How much money did you spent on your expense?\n";
    do{
        std::cin  >> expense;

        if (invalid_input() == true){
            continue;
        }

        if (expense > 0 && expense <= curr_account.current_money){
            break;
        }else {
            std:: cout << RED<<"Invalid number, Try again:\n"<<RESET;
            continue;
        }
    }while(1);

    std::cout << "Set a description for the transaction\n";
    std::cin.ignore();
    std::getline(std:: cin,temp.description);

    //account update
    temp.type = "out";
    temp.amount = expense;
    curr_account.current_money = curr_account.current_money - expense;
    if(expense <= curr_account.for_spendings){
        curr_account.for_spendings = curr_account.for_spendings - expense;
    }
    if(expense > curr_account.for_savings + curr_account.for_spendings){
        curr_account.for_spendings = 0;
        curr_account.for_savings = 0;
    }
    else{
        curr_account.for_savings = curr_account.for_savings - (expense - curr_account.for_spendings);
        curr_account.for_spendings = 0;
        if (curr_account.current_money != 0){
            std :: cout << RED <<"\nWarning: Your spending wallet is empty and now you spent money from your savinigs\n"<< RESET;
        }
    }

    if (curr_account.current_money == 0){
        std :: cout << RED <<"\nWarning: Now all your wallets are empty...\n"<<RESET;
    }
    curr_account.trans_numb++;
    curr_account.trans_history.push_back(temp);
}

void view_account_balance(account_balance &curr_account){
    std:: string ans;
    double spend=0.0, save=0.0;

    std :: cout << "\nYour current money:   " <<curr_account.current_money << "\n" << "Your savings:   "<< curr_account.for_savings << "\n" 
                << "The money to spend remaining:" << curr_account.for_spendings << "\n";
    while(1){
        std :: cout << "Do you want to reorganize your wallets?\n" << "y (yes) / n (no)?\n";
        std :: cin >> ans;

        if (ans == "y"){
            while(1){
                std :: cout << "spending wallet: ";
                std :: cin >> spend;
                if (invalid_input() == true){
                   continue;
                }
                if (spend > curr_account.current_money){
                    std :: cout << RED<< "This is not possible.Try again\n"<< RESET;
                    continue;
                }
                std :: cout << "saving wallet: ";
                std :: cin >> save;
                if (invalid_input() == true){
                   continue;
                }
                if (save > curr_account.current_money-spend){
                    std :: cout <<RED<< "This is not possible.Try again\n"<< RESET;
                    continue;
                }
                curr_account.for_savings = save;
                curr_account.for_spendings = spend;
                break;
            }
            break;
        }
        else if (ans == "n"){break;}
        else{
            std:: cout <<RED<< "\nThis option does not exist.Try again\n"<< RESET;
            continue;
        }
    }

}

void view_trans_history(account_balance &curr_account){
    
    if(curr_account.trans_history.size() == 0){
        std:: cout << RED<<"No transaction history yet\n"<< RESET;
    }
    else{
        for(int i=0; i<curr_account.trans_history.size(); i++){
            if(curr_account.trans_history[i].type == "in"){std:: cout << GREEN;}
            if(curr_account.trans_history[i].type == "out"){std:: cout << RED;}

            std:: cout << "Transaction number "<< i+1 << ":"<<"  Type: " <<curr_account.trans_history[i].type <<" / Amount: " << curr_account.trans_history[i].amount 
               <<"$"  <<" / Description: " << curr_account.trans_history[i].description << "\n";
        }
        std :: cout <<RESET;
    }
}

int main(){
    int answer=0;
    account_balance curr_account;

    load_data(curr_account);

    do{
        std::cout << BLUE << "\nMain menu:\n 1.Add income\n 2.Add expense\n 3.View current balance\n 4.View transanction history\n 5.Quit\n" << RESET;
        std :: cout << "\nChoose a number from 1 to 5:  ";
        std::cin >> answer;
       
        if (invalid_input() == true){
            continue;
        }

        if(answer == 1){
            add_income(curr_account);
        }
        else if(answer == 2){
            add_expense(curr_account);
        }
        else if(answer == 3){
            view_account_balance(curr_account);
        }
        else if(answer == 4){
            view_trans_history(curr_account);
        }
        else if(answer == 5){
            break;
        }
        else {
            std::cout << RED << "This choice does not exist, try again" <<RESET ;
            continue;
        } 
    }while(answer != 5);

    save_data(curr_account);

    return 0;
}

