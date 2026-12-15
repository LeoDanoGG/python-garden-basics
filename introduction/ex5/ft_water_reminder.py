# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_water_reminder.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: legomez <legomez@student.42madrid.com>     +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/14 14:39:18 by legomez           #+#    #+#              #
#    Updated: 2026/12/14 14:39:19 by legomez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_water_reminder():
    time = int(input("Days since last watering: "))
    if (time > 2):
        print("Water the plants!")
    else:
        print("Plants are fine")
