# Camera lens, 6 elements, 11.74 mm, f/1.92

- lens: US12669682B2/embodiment-9
- source: US12669682B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.74
- f_number: 1.92
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 11.74 mm at f/1.92, with a half field of 22.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.655 | air | stop |
| 2 | 3.433 | 2.144 | 1.54 / 59.7 | element 1, asphere |
| 3 | 6.8727 | 0.06 | air | asphere |
| 4 | 12.6887 | 0.4 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.3072 | 0.15 | air | asphere |
| 6 | 2.114 | 0.651 | 1.566 / 37.4 | element 3, asphere |
| 7 | 2.7354 | 0.731 | air | asphere |
| 8 | infinity | 0.706 | air |  |
| 9 | -7.0754 | 0.426 | 1.639 / 23.5 | element 4, asphere |
| 10 | -10.1705 | -0.51 | air | asphere |
| 11 | infinity | 0.791 | air |  |
| 12 | -2.8487 | 0.966 | 1.566 / 37.4 | element 5, asphere |
| 13 | -1.8954 | 0.061 | air | asphere |
| 14 | -19.9601 | 0.795 | 1.562 / 44.6 | element 6, asphere |
| 15 | 9.5123 | 4.074 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 1.047 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.282714 | -1.33873651E-04 | 3.34629002E-04 | 2.6139184E-06 | -4.00635793E-04 | 4.76862454E-04 | -2.95113981E-04 | 1.15684473E-04 |
| 3 | -0.0274771 | -2.93627859E-02 | 9.33517629E-03 | 1.02195395E-02 | -1.78544642E-02 | 1.3529221E-02 | -6.48224489E-03 | 2.14516225E-03 |
| 4 | 3.02126 | -1.1458112E-02 | 3.12377148E-02 | -3.15727755E-02 | 2.74370534E-02 | -2.11352994E-02 | 1.28564511E-02 | -5.78868637E-03 |
| 5 | 0.357782 | -3.60918513E-02 | 8.63285308E-02 | -1.19375715E-01 | 1.29943933E-01 | -1.12392459E-01 | 7.59763374E-02 | -3.95233463E-02 |
| 6 | -0.987407 | -6.60402489E-02 | 8.40957062E-02 | -1.3428734E-01 | 1.829611E-01 | -1.95372413E-01 | 1.57780892E-01 | -9.50210053E-02 |
| 7 | -0.867678 | -1.03402752E-02 | -6.54554016E-03 | 2.73152691E-02 | -6.73605178E-02 | 1.07682897E-01 | -1.18317717E-01 | 9.2516829E-02 |
| 9 | 0.506797 | -2.2198035E-02 | 8.7528205E-04 | 1.1304636E-02 | -4.63876932E-02 | 8.19113093E-02 | -9.146483E-02 | 7.14485259E-02 |
| 10 | -19.1804 | -1.85354177E-02 | -2.67047506E-03 | 3.11263891E-02 | -6.81469675E-02 | 8.18262195E-02 | -6.41014795E-02 | 3.47075387E-02 |
| 12 | -0.964564 | 5.51053735E-03 | -5.27129389E-03 | 3.96131617E-02 | -7.01211129E-02 | 6.99581513E-02 | -4.44333912E-02 | 1.80256343E-02 |
| 13 | -1.16037 | -3.50646743E-02 | 1.15668847E-01 | -1.56956574E-01 | 1.43885805E-01 | -9.62739497E-02 | 4.83977721E-02 | -1.84743017E-02 |
| 14 | -43.5504 | -8.37160119E-02 | 1.25825028E-01 | -1.40569683E-01 | 1.08068228E-01 | -5.94168511E-02 | 2.3886095E-02 | -7.10662433E-03 |
| 15 | -93.7696 | -4.67564115E-02 | 2.24802238E-02 | -9.66823517E-03 | 1.73230057E-03 | 8.78022484E-04 | -8.07012366E-04 | 3.21543741E-04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | -3.07201244E-05 | 5.6725739E-06 | -7.30466428E-07 | 6.44101853E-08 | -3.70970383E-09 | 1.25777222E-10 | -1.90429113E-12 |
| 3 | -5.06144726E-04 | 8.59123295E-05 | -1.04188529E-05 | 8.81101354E-07 | -4.93695245E-08 | 1.64736497E-09 | -2.47829658E-11 |
| 4 | 1.88897123E-03 | -4.42898118E-04 | 7.37109293E-05 | -8.49064849E-06 | 6.43464236E-07 | -2.88627296E-08 | 5.80637134E-10 |
| 5 | 1.56128788E-02 | -4.61799879E-03 | 1.00268465E-03 | -1.54729083E-04 | 1.60333636E-05 | -9.98492238E-07 | 2.81973476E-08 |
| 6 | 4.23902345E-02 | -1.3894102E-02 | 3.29402859E-03 | -5.48566051E-04 | 6.07763694E-05 | -4.0176299E-06 | 1.19782817E-07 |
| 7 | -5.23185242E-02 | 2.14660445E-02 | -6.33092017E-03 | 1.30842657E-03 | -1.7993375E-04 | 1.47928307E-05 | -5.50241835E-07 |
| 9 | -4.06228983E-02 | 1.70446392E-02 | -5.2444797E-03 | 1.15106924E-03 | -1.70280025E-04 | 1.5170828E-05 | -6.13139406E-07 |
| 10 | -1.33424807E-02 | 3.70100488E-03 | -7.46682506E-04 | 1.08914216E-04 | -1.10856496E-05 | 7.12306143E-07 | -2.17562588E-08 |
| 12 | -4.25690095E-03 | 3.18019544E-04 | 1.28550839E-04 | -4.65202052E-05 | 7.04375212E-06 | -5.41099497E-07 | 1.7221173E-08 |
| 13 | 5.35444582E-03 | -1.16738699E-03 | 1.87755301E-04 | -2.15393643E-05 | 1.66289312E-06 | -7.72465945E-08 | 1.62834486E-09 |
| 14 | 1.57129748E-03 | -2.57142267E-04 | 3.0710037E-05 | -2.60039183E-06 | 1.47838745E-07 | -5.05836274E-09 | 7.86626101E-11 |
| 15 | -8.09589728E-05 | 1.39256988E-05 | -1.66500222E-06 | 1.36510504E-07 | -7.33153914E-09 | 2.32500578E-10 | -3.30093413E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.74 | mm | 0.047 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.43 | mm | 0.0834 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.07 | mm | 0.0806 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.92 | mm | 0.0954 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -38.47 | mm | 0.308 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.32 | mm | 0.0586 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.36 | mm | 0.0909 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
