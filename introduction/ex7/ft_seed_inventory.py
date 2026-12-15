# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_seed_inventory.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: legomez <legomez@student.42madrid.com>     +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/14 14:39:31 by legomez           #+#    #+#              #
#    Updated: 2026/12/14 14:39:32 by legomez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if (unit == "packets"):
        print(f"{seed_type.title()} seeds: {quantity} {unit} available")
    elif (unit == "grams"):
        print(f"{seed_type.title()} seeds: {quantity} {unit} total")
    elif (unit == "area"):
        print(f"{seed_type.title()} seeds: covers {quantity} square meters")
    else:
        print("Unknown unit type")
