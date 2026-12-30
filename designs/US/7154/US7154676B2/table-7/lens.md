# Lithography lens without mirrors for 158 nm, NA 0.95

- lens: US7154676B2/table-7
- source: US7154676B2
- example: Table 7, FIG. 4, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.95
- wavelength_um: 0.157629
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss, with a very high aperture
for a lens in air. It has 29 lenses and plates of calcium fluoride, and 13 surfaces are aspheric.
The beam is narrow at only one place, which keeps the lens short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 157.629 nm, the wavelength of the patent: CaF2 1.55929035. The gas between the lenses
  has an index of its own in the table: N2V157 1.00031429.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 27.2 from surface 1, in a medium N2V157.
- Stop: surface 44.
- Numerical aperture at the object 0.2375.
- Field: image heights up to 11.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.078880752 | N2V157 |  |
| 2 | 1045.31437386 | 7.513476207 | CaF2 | asphere |
| 3 | 114.248430605 | 5.626540893 | N2V157 |  |
| 4 | 186.055500442 | 9.260588934 | CaF2 | asphere |
| 5 | 182.393999171 | 22.566534529 | N2V157 |  |
| 6 | -183.513133835 | 7.502341067 | CaF2 |  |
| 7 | 283.035779024 | 6.154441203 | N2V157 | asphere |
| 8 | 401.580615857 | 36.640413384 | CaF2 |  |
| 9 | -281.777697307 | 0.861477292 | N2V157 |  |
| 10 | 353.134032777 | 21.777939897 | CaF2 | asphere |
| 11 | 6025.44176631 | 0.939333289 | N2V157 |  |
| 12 | 215.727113313 | 16.642509432 | CaF2 |  |
| 13 | 311.039356614 | 1.720069535 | N2V157 |  |
| 14 | 228.409410676 | 53.091993802 | CaF2 |  |
| 15 | -758.217583901 | 0.7 | N2V157 |  |
| 16 | 132.798453265 | 34.216733306 | CaF2 |  |
| 17 | 325.068121782 | 0.70037649 | N2V157 |  |
| 18 | 274.5427647 | 14.522646582 | CaF2 |  |
| 19 | 338.880545591 | 0.701615532 | N2V157 |  |
| 20 | 290.554636535 | 35.428116482 | CaF2 |  |
| 21 | 3517.01912877 | 8.536647573 | N2V157 |  |
| 22 | -432.647390565 | 7.503695666 | CaF2 |  |
| 23 | 351.06695068 | 27.713652572 | N2V157 | asphere |
| 24 | -96.698497704 | 6.78615504 | CaF2 |  |
| 25 | 409.131134381 | 22.127454363 | N2V157 |  |
| 26 | -112.905403831 | 7.51438752 | CaF2 |  |
| 27 | 648.671802143 | 18.457185848 | N2V157 |  |
| 28 | -184.515622336 | 13.993219919 | CaF2 |  |
| 29 | 1230.99285282 | 11.356478659 | N2V157 |  |
| 30 | -2362.59392768 | 29.065160418 | CaF2 |  |
| 31 | -316.217892752 | 1.235135355 | N2V157 | asphere |
| 32 | -382.37964539 | 44.746901069 | CaF2 |  |
| 33 | -129.769453881 | 0.793115744 | N2V157 |  |
| 34 | 340.264743344 | 12.064670296 | CaF2 |  |
| 35 | 229.694535355 | 31.128991673 | N2V157 |  |
| 36 | 1287.33002558 | 9.736539177 | CaF2 | asphere |
| 37 | 364.756756968 | 9.358478921 | N2V157 |  |
| 38 | 397.094346162 | 41.82785329 | CaF2 |  |
| 39 | -976.995908198 | 0.786915821 | N2V157 |  |
| 40 | 410.514102518 | 80.508348674 | CaF2 |  |
| 41 | -324.940917692 | 28.497218849 | N2V157 | asphere |
| 42 | -210.57608985 | 12.7240407 | CaF2 |  |
| 43 | -405.186570491 | 54.1276652 | N2V157 | asphere |
| 44 | infinity | -32.315024 | N2V157 | diaphragm |
| 45 | 367.399928082 | 12.7240407 | CaF2 | asphere |
| 46 | 234.556148176 | 15.77614572 | N2V157 |  |
| 47 | 262.828171603 | 81.19550369 | CaF2 |  |
| 48 | -725.847919437 | 0.700158254 | N2V157 | asphere |
| 49 | 246.701752532 | 66.006758182 | CaF2 |  |
| 50 | -2127.65659597 | 0.7 | N2V157 | asphere |
| 51 | 139.223624657 | 30.839009177 | CaF2 |  |
| 52 | 186.041725727 | 0.7 | N2V157 |  |
| 53 | 144.468793673 | 48.246174525 | CaF2 |  |
| 54 | 576.304531006 | 11.297930555 | N2V157 | asphere |
| 55 | -1203.254778 | 12.806934866 | CaF2 |  |
| 56 | 670.188680719 | 2.550471395 | N2V157 |  |
| 57 | 358.370758649 | 16.12642042 | CaF2 |  |
| 58 | -2011.36721658 | 2.18126412 | N2V157 |  |
| 59 | infinity | 7.5 | CaF2 |  |
| 60 | infinity | 7 | N2V157 |  |

CaF2 is calcium fluoride with the index 1.55929035. N2V157 is nitrogen with the index 1.00031429.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.43214516E-07 | -1.05523323E-11 | 1.33937296E-14 | -3.81541827E-18 | 7.71238693E-22 | -1.24242959E-25 | 1.04382716E-29 |
| 4 | 0 | 4.22469071E-07 | -2.02044975E-11 | -9.99096667E-15 | 2.57319928E-18 | -3.5540424E-22 | 2.76031008E-26 | -1.0442536E-30 |
| 7 | 0 | 6.69007068E-08 | -8.14794171E-12 | 1.44046983E-16 | -6.18733673E-20 | 1.33863248E-24 | 6.01771051E-28 | -4.18169671E-32 |
| 10 | 0 | 2.09103125E-08 | 3.74013441E-13 | -4.28287142E-17 | -7.74198571E-21 | 7.15651505E-25 | -2.00926873E-29 | -1.13570242E-34 |
| 23 | 0 | 2.79935405E-07 | 1.51575623E-11 | 1.48076409E-15 | 1.82749522E-19 | 4.42569184E-23 | -6.88248081E-27 | 2.98012936E-30 |
| 31 | 0 | 3.37616068E-08 | -1.35772165E-12 | -9.13855026E-17 | 2.55494973E-21 | 8.18743728E-26 | -3.21333945E-30 | -1.70882417E-34 |
| 36 | 0 | 3.39133645E-09 | -1.01165561E-13 | -4.16392158E-18 | -4.60775252E-23 | -4.18366165E-27 | -3.56809896E-32 | 6.85585311E-36 |
| 41 | 0 | -1.50447859E-09 | -4.05442091E-14 | -7.06684952E-19 | -2.92843853E-23 | 4.58323842E-28 | 2.24810472E-32 | 3.26320529E-37 |
| 43 | 0 | -1.43187993E-09 | 8.61397718E-15 | -4.27133053E-19 | -1.67623847E-23 | 7.56870039E-28 | 4.59600825E-32 | -1.56107786E-36 |
| 45 | 0 | -7.40459945E-09 | -9.68327166E-15 | 4.20547857E-18 | -2.29946961E-23 | 1.66748551E-27 | 4.76274324E-32 | -1.4167665E-36 |
| 48 | 0 | -1.11964446E-09 | 1.27445676E-13 | -6.74866729E-20 | 3.35598915E-23 | 1.67085809E-27 | -9.92306326E-33 | 4.04149705E-37 |
| 50 | 0 | 1.68697911E-09 | 6.7151901E-14 | -1.12711844E-18 | -3.58730491E-23 | 4.82205527E-28 | 2.73665299E-32 | -6.49697083E-37 |
| 54 | 0 | 8.11862732E-10 | 9.24410971E-14 | 4.20674572E-18 | 1.09384658E-21 | -1.19932277E-25 | 5.78613553E-30 | -3.28204739E-34 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.95 |  | 0.0095 | printed | text |
| image | paraxial image behind the last surface of the table |  | 7 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The separate plane in the wide part near the wafer is taken.
- The whole length from reticle to wafer is 1069.47 mm, as printed.
- The row number 26 is printed as 25.
- Aperture: the numerical aperture 0.95 at the image is printed. The one at the object is this times
  the magnification.
- Field: the field size of 6 x 22 mm is printed. This is half its diagonal.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
