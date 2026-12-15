# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_harvest_total.py                                :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: legomez <legomez@student.42madrid.com>     +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/14 14:39:08 by legomez           #+#    #+#              #
#    Updated: 2026/12/14 14:39:09 by legomez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_harvest_total():
    total = 0
    total += int(input("Day 1 harvest: "))
    total += int(input("Day 2 harvest: "))
    total += int(input("Day 3 harvest: "))
    print(f"Total harvest: {total}")
