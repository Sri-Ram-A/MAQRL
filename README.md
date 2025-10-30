https://docs.diambra.ai/#installation
Just folowed this for installing (I used windows and i use miniconda for pytorch version compatible with my computer)
Installation
Register on our website, it requires just a few clicks and is 100% free

Install Docker Desktop (Linux | Windows | MacOS) and make sure you have permissions to run it (see here). On Linux, it’s usually enough to run sudo usermod -aG docker $USER, log out and log back in.

Install DIAMBRA Command Line Interface: python3 -m pip install diambra. This command should find the proper binary for your OS architecture, but in case it does not, you can manually download and install it from the GitHub releases.

Install DIAMBRA Arena: python3 -m pip install diambra-arena
I used pip since conda doesnt support this


i ran diambra arena list-roms ans used ctrl+F to search tekken

 Title: Tekken Tag Tournament - game_id: tektagt
   Difficulty levels: Min 1 - Max 9
   SHA256 sum: 57be777eae0ee9e1c035a64da4c0e7cb7112259ccebe64e7e97029ac7f01b168
   Original ROM name: tektagtac.zip
   Search keywords: ['TEKKEN TAG TOURNAMENT [ASIA] (CLONE)', 'tekken-tag-tournament-asia-clone', '108661', 'wowroms']
   Notes: Rename the rom from tektagtac.zip to tektagt.zip
   Characters list: ['Xiaoyu', 'Yoshimitsu', 'Nina', 'Law', 'Hwoarang', 'Eddy', 'Paul', 'King', 'Lei', 'Jin', 'Baek', 'Michelle', 'Armorking', 'Gunjack', 'Anna', 'Brian', 'Heihachi', 'Ganryu', 'Julia', 'Jun', 'Kunimitsu', 'Kazuya', 'Bruce', 'Kuma', 'Jack-Z', 'Lee', 'Wang', 'P.Jack', 'Devil', 'True Ogre', 'Ogre', 'Roger', 'Tetsujin', 'Panda', 'Tiger', 'Angel', 'Alex', 'Mokujin', 'Unknown']


Check ROM(s) validity running:

i dowanloded rom from wowroms
   diambra arena check-roms /absolute/path/to/roms/folder/romFileName.zip

To execute the script run:
conda activate pytorch-rl
diambra run -r /absolute/path/to/roms/folder/ python script.py
diambra run -r C:\Users\SriRam.A\Documents\sr_proj\QRL\roms python demo.py
pip uninstall opencv-python-headless opencv-python
pip install opencv-python
 u need to have wifi 
60mb was game
docker image : 1.5 gb 

## The below code is if u are not using opencv(not working for me)
https://sourceforge.net/projects/vcxsrv/
set DISPLAY=host.docker.internal:0.0
echo %DISPLAY%


docker run --rm -e DISPLAY=host.docker.internal:0.0 alpine sh -c "apk add --no-cache xeyes && xeyes"

If this doesn't show eyes, your X server connection isn't working.

