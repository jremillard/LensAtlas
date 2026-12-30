# Lithography lens for 157 nm, NA 0.9, table 6

- lens: US6646718B2/table-6
- source: US6646718B2
- example: Table 6, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.9
- wavelength_um: 0.15763
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 157 nm, by Carl Zeiss,
from the patent "Projection objective having adjacently mounted aspheric lens surfaces". Pairs of
aspheric surfaces face each other, which allows a high numerical aperture at a short length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 27.17147584 from surface 1, in a medium 1.00031429.
- Stop: surface 44.
- Numerical aperture at the object 0.225.
- Field: image heights up to 11.54.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.602670797 | 1.00031429 |  |
| 2 | 900.198243311 | 15.151284556 | 1.55929035 | asphere |
| 3 | -235.121108435 | 9.531971079 | 1.00031429 |  |
| 4 | -167.185917779 | 8.294716452 | 1.55929035 |  |
| 5 | -132.67351951 | 14.020355779 | 1.00031429 |  |
| 6 | -333.194588652 | 9.89380982 | 1.55929035 |  |
| 7 | -155.450516203 | 15.930502944 | 1.00031429 |  |
| 8 | -73.572316296 | 7.64197758 | 1.55929035 |  |
| 9 | -68.248613899 | 2.881720302 | 1.00031429 | asphere |
| 10 | -86.993585564 | 5.09465172 | 1.55929035 | asphere |
| 11 | -238.150965327 | 5.37913078 | 1.00031429 |  |
| 12 | -165.61392087 | 5.09465172 | 1.55929035 |  |
| 13 | 153.417884485 | 34.150169591 | 1.00031429 |  |
| 14 | -92.06100999 | 5.09465172 | 1.55929035 |  |
| 15 | 8491.086261873 | 19.673523795 | 1.00031429 | asphere |
| 16 | -407.131300451 | 30.380807138 | 1.55929035 |  |
| 17 | -140.620317156 | 0.761662684 | 1.00031429 |  |
| 18 | -4831.804853654 | 50.269660218 | 1.55929035 | asphere |
| 19 | -192.197373609 | 1.688916911 | 1.00031429 |  |
| 20 | -367.718684892 | 21.2277155 | 1.55929035 |  |
| 21 | -233.628547894 | 2.224071019 | 1.00031429 |  |
| 22 | 709.58585508 | 28.736922725 | 1.55929035 |  |
| 23 | 1238.859445357 | 9.12068472 | 1.00031429 |  |
| 24 | 1205.457051945 | 49.281218258 | 1.55929035 |  |
| 25 | -285.321880705 | 1.625271224 | 1.00031429 |  |
| 26 | 137.54959171 | 56.71854374 | 1.55929035 |  |
| 27 | -4380.301012978 | 0.623523902 | 1.00031429 | asphere |
| 28 | 2663.880214408 | 6.79286896 | 1.55929035 |  |
| 29 | 149.18497973 | 15.779049257 | 1.00031429 |  |
| 30 | 281.093108064 | 6.79286896 | 1.55929035 |  |
| 31 | 184.030288413 | 32.341552355 | 1.00031429 |  |
| 32 | -222.157416308 | 5.09465172 | 1.55929035 |  |
| 33 | 101.254238115 | 56.792834221 | 1.00031429 | asphere |
| 34 | -106.980638018 | 5.09465172 | 1.55929035 |  |
| 35 | 1612.30547113 | 20.581065398 | 1.00031429 |  |
| 36 | -415.596135628 | 26.398111993 | 1.55929035 |  |
| 37 | -204.680044631 | 0.71334396 | 1.00031429 |  |
| 38 | -646.696622394 | 25.86734076 | 1.55929035 |  |
| 39 | -231.917626896 | 0.766268682 | 1.00031429 |  |
| 40 | -790.657607677 | 23.400482872 | 1.55929035 |  |
| 41 | -294.872053725 | 0.721402031 | 1.00031429 |  |
| 42 | 786.625567756 | 40.932308205 | 1.55929035 |  |
| 43 | -431.247283013 | 12.7366293 | 1.00031429 |  |
| 44 | infinity | -8.4910862 | 1.00031429 | stop |
| 45 | 295.022653593 | 20.185109438 | 1.55929035 | asphere |
| 46 | 449.912291916 | 0.619840486 | 1.00031429 |  |
| 47 | 358.934076212 | 48.662890509 | 1.55929035 |  |
| 48 | -622.662988878 | 30.955714157 | 1.00031429 |  |
| 49 | -224.404889753 | 12.7366293 | 1.55929035 |  |
| 50 | -251.15457151 | 16.079850229 | 1.00031429 | asphere |
| 51 | -193.582989843 | 16.510083506 | 1.55929035 | asphere |
| 52 | -198.077570749 | 0.880353872 | 1.00031429 |  |
| 53 | 206.241795157 | 19.927993542 | 1.55929035 |  |
| 54 | 338.140581666 | 0.925956949 | 1.00031429 |  |
| 55 | 111.017549581 | 24.580089962 | 1.55929035 |  |
| 56 | 169.576109839 | 0.777849447 | 1.00031429 |  |
| 57 | 117.982165264 | 31.16106563 | 1.55929035 |  |
| 58 | 921.219058213 | 6.934980174 | 1.00031429 | asphere |
| 59 | infinity | 22.260797322 | 1.55929035 |  |
| 60 | infinity | 4.2455431 | 1.00031429 |  |
| 61 | infinity | 21.2277155 | 1.55929035 |  |
| 62 | infinity | 8.4910862 | 1.00031429 |  |

The number in the material column is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.28594437E-07 | 8.50731836E-13 | 1.1637562E-16 | 2.28674275E-19 | -1.23202729E-22 | 3.32056239E-26 | -4.28323389E-30 |
| 9 | -1.3312 | -4.03355456E-07 | 2.25776586E-11 | -2.19259878E-14 | 4.32573397E-18 | -7.92477159E-22 | 7.57618874E-26 | -7.14962797E-30 |
| 10 | -1.1417 | 1.33637337E-07 | 1.56787758E-11 | -1.64362484E-14 | 3.59793786E-18 | -5.11312568E-22 | 1.70636633E-26 | 1.82384731E-30 |
| 15 | 0 | 1.3474512E-07 | -2.19807543E-11 | 1.20275881E-15 | 4.39597377E-20 | -2.37132819E-23 | 2.87510939E-27 | -1.42065162E-31 |
| 18 | 0 | 6.85760526E-09 | -4.84524868E-13 | -6.2875135E-18 | -3.72607209E-22 | 3.25276841E-26 | -4.05509974E-33 | -3.98843079E-35 |
| 27 | 0 | 2.24737416E-08 | -4.4504377E-13 | -4.10272049E-17 | 4.31632628E-21 | -3.27538237E-25 | 1.44053025E-29 | -2.7685849E-34 |
| 33 | 0 | -2.83553693E-08 | -1.12122261E-11 | -2.05192812E-16 | -1.5552508E-20 | -4.77093112E-24 | 8.39331135E-28 | -8.97313681E-32 |
| 45 | 0.0421 | 7.07310826E-10 | -2.00157185E-14 | -9.33825109E-20 | 1.27125854E-24 | 1.94008709E-27 | -6.11989858E-32 | 2.92367322E-36 |
| 50 | 0 | 3.02835805E-10 | -2.40484062E-14 | -3.22339189E-19 | 1.64516979E-22 | -8.51268614E-27 | 2.09276792E-31 | -4.74605669E-36 |
| 51 | 0 | -3.99248993E-10 | 5.79276562E-14 | 3.53241478E-18 | -4.57872308E-23 | -6.29695208E-27 | 1.57844931E-31 | -2.1926613E-36 |
| 58 | 0 | 4.40737732E-08 | 1.52385268E-12 | -5.44510329E-16 | 6.32549789E-20 | -4.58358203E-24 | 1.92230388E-28 | -3.11311258E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.9. The one at the object is
  calculated with the magnification.
- Field: 7 mm x 22 mm on the wafer. Half the diagonal is 11.54 mm.
- Stop: the text puts the diaphragm in this group of lenses. The table does not mark it. Surface 44
  is the only plane there without glass, so it is taken.
- The spaces between the lenses are filled with gas (nitrogen, helium or air). The material column
  gives its index, a little above 1.
- With NA 0.9 the path difference on the axis is 0.052 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
