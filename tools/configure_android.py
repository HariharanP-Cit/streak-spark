from pathlib import Path
import shutil, xml.etree.ElementTree as E
base=Path('android/app/src/main'); source=Path('native/android'); dest=base/'kotlin/com/streakspark/streak_spark';dest.mkdir(parents=True,exist_ok=True)
for f in ['MainActivity.kt','SparkWidget.kt']:shutil.copy(source/f,dest/f)
for folder,f in [('layout','spark_widget.xml'),('xml','spark_widget_info.xml')]:
 p=base/'res'/folder;p.mkdir(parents=True,exist_ok=True);shutil.copy(source/f,p/f)
ns='http://schemas.android.com/apk/res/android';E.register_namespace('android',ns);a=lambda k:'{'+ns+'}'+k
p=base/'AndroidManifest.xml';tree=E.parse(p);root=tree.getroot();app=root.find('application');app.set(a('label'),'Streak Spark')
for name in ['android.permission.POST_NOTIFICATIONS','android.permission.RECEIVE_BOOT_COMPLETED','android.permission.INTERNET']:
 if not any(x.get(a('name'))==name for x in root.findall('uses-permission')):E.SubElement(root,'uses-permission',{a('name'):name})
for name,exported,actions in [('com.dexterous.flutterlocalnotifications.ScheduledNotificationReceiver','false',[]),('com.dexterous.flutterlocalnotifications.ScheduledNotificationBootReceiver','false',['android.intent.action.BOOT_COMPLETED','android.intent.action.MY_PACKAGE_REPLACED']),('.SparkWidget','false',['android.appwidget.action.APPWIDGET_UPDATE'])]:
 if any(x.get(a('name'))==name for x in app.findall('receiver')):continue
 r=E.SubElement(app,'receiver',{a('name'):name,a('exported'):exported})
 if actions:
  i=E.SubElement(r,'intent-filter')
  for action in actions:E.SubElement(i,'action',{a('name'):action})
 if name=='.SparkWidget':E.SubElement(r,'meta-data',{a('name'):'android.appwidget.provider',a('resource'):'@xml/spark_widget_info'})
tree.write(p,encoding='utf-8',xml_declaration=True)
p=Path('android/app/build.gradle.kts');s=p.read_text();s=s.replace('sourceCompatibility = JavaVersion.VERSION_17','sourceCompatibility = JavaVersion.VERSION_17');s=s.replace('compileOptions {','compileOptions {\n        isCoreLibraryDesugaringEnabled = true',1);s+='\n dependencies { coreLibraryDesugaring("com.android.tools:desugar_jdk_libs:2.1.4") }\n';p.write_text(s)
