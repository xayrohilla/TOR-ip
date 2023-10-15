import os
choice = input('To install press (Y) to exit press (N) >> ')
run = os.system
if str(choice) =='Y' or str(choice)=='y':

    run('chmod 777 xayTOR.py')
    run('mkdir /usr/share/xayip')
    run('cp xayTOR.py /usr/share/xayip/xayTOR.py')

    cmnd=(' #! /bin/sh \n exec python3 /usr/share/xayip/xayTOR.py "$@"')
    with open('/usr/bin/xayip','w')as file:
        file.write(cmnd)
    run('chmod +x /usr/bin/xayip & chmod +x /usr/share/xayip/xayTOR.py')
    print('''\n\nCongratulation Xay Tor Ip Changer is installed successfully \nfrom now just type \x1b[6;30;42mxayip\x1b[0m in terminal ''')
if str(choice)=='N' or str(choice)=='n':
    run('rm -r /usr/share/xayip ')
    run('rm /usr/bin/xayip ')
    print('Xay Tor ip changer has been removed successfully')
