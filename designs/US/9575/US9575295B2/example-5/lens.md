# Camera lens, 14 elements, 6.3 mm, f/2.05

- lens: US9575295B2/example-5
- source: US9575295B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 2.05
- half_field_deg: 42.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 10 aspheric surfaces. The focal length is 6.3 mm at f/2.05, with a half field of 42.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.7831 | 1.1098 | 2.001 / 29.13 | element 1 |
| 2 | 31.1028 | 5.9998 | 1.59282 / 68.63 | element 2 |
| 3 | -1101.8466 | 0.0999 | air |  |
| 4 | 29.4153 | 4.2999 | 1.741 / 52.64 | element 3 |
| 5 | 106.3868 | 0.3998 | air |  |
| 6 | 109.6711 | 0.6998 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 6.6001 | 4.8002 | air | asphere |
| 8 | -19.2307 | 0.7248 | 1.881 / 40.14 | element 5 |
| 9 | 89.0817 | 0.2002 | air |  |
| 10 | 25.718 | 2.0756 | 1.95906 / 17.47 | element 6 |
| 11 | -74.0665 | 18.6107 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | 9.0244 | 2.5279 | 1.68893 / 31.08 | element 7, asphere |
| 14 | 249.9818 | 0.2384 | air | asphere |
| 15 | 13.1272 | 1.9801 | 1.48749 / 70.23 | element 8 |
| 16 | 67.168 | 0.4998 | 2.00272 / 19.32 | element 9 |
| 17 | 11.4878 | 1.5874 | air |  |
| 18 | -74.2412 | 0.8001 | 1.82115 / 24.06 | element 10, asphere |
| 19 | 59.4877 | 1.0002 | air | asphere |
| 20 | 12.6832 | 3.8566 | 1.497 / 81.54 | element 11 |
| 21 | -10.0072 | 3.2922 | air |  |
| 22 | -125.1482 | 2.0089 | 1.58144 / 40.75 | element 12 |
| 23 | -12.1282 | 0.82 | air |  |
| 24 | -5.8602 | 0.7 | 1.8208 / 42.71 | element 13, asphere |
| 25 | 260.0013 | 2 | air | asphere |
| 26 | 20.0121 | 2.7999 | 1.80139 / 45.45 | element 14, asphere |
| 27 | -24.9998 | 2 | air | asphere |
| 28 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.1172 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -1.2057957E-17 | -1.0249003E-03 | 9.4610615E-04 | -4.5705579E-04 | 1.2490376E-04 | -1.7279686E-05 | 1.5410482E-07 |
| 7 | -0.57845546 | 2.2237999E-17 | -1.2060965E-03 | 1.4521337E-03 | -9.1422464E-04 | 3.4764267E-04 | -7.3828856E-05 | 4.4260352E-06 |
| 13 | 0 | 4.7908429E-19 | 9.6511147E-05 | -2.1005387E-04 | 9.005379E-05 | -4.7302047E-06 | -7.3783985E-06 | 1.98359E-06 |
| 14 | 0 | -4.630346E-19 | -2.7640832E-05 | 6.3789093E-05 | -7.221342E-05 | 2.8266803E-05 | 6.2923394E-07 | -2.1663839E-06 |
| 18 | 0 | -2.0458451E-16 | -2.8980293E-03 | 8.0225905E-03 | -8.4588986E-03 | 4.8887981E-03 | -1.5373525E-03 | 1.8710345E-04 |
| 19 | 0 | 1.016347E-17 | -1.67176E-03 | 5.9909673E-03 | -5.8465846E-03 | 2.979672E-03 | -6.9993383E-04 | -1.9468812E-05 |
| 24 | 0 | -5.5442648E-17 | 5.1536867E-03 | -9.348937E-04 | 8.6952639E-04 | -1.3648231E-03 | 9.20993E-04 | -3.1080406E-04 |
| 25 | 0 | -2.5402009E-17 | 2.7299722E-03 | 2.4229348E-03 | -3.0680909E-03 | 1.3604732E-03 | -1.7068936E-04 | -8.7758621E-05 |
| 26 | 0 | -7.2197622E-16 | -8.6306366E-03 | 1.1992403E-02 | -7.6025525E-03 | 2.5051015E-03 | -3.5596664E-04 | -2.6665483E-05 |
| 27 | 0 | -2.2868903E-16 | -1.1431415E-02 | 1.7030404E-02 | -1.1463966E-02 | 4.2416983E-03 | -8.3376563E-04 | 4.5991187E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|
| 6 | 3.2572581E-07 | -4.3539699E-08 | 8.113669E-10 | 2.8864168E-10 | -2.6266337E-11 | 7.2295141E-13 |
| 7 | 1.7599136E-06 | -4.3912469E-07 | 2.4509932E-08 | 4.2330047E-09 | -7.0643466E-10 | 3.1147765E-11 |
| 13 | 4.3816788E-08 | -8.2817458E-08 | 6.8059646E-09 | 1.0959477E-09 | -1.4432454E-10 | 0 |
| 14 | 1.9661523E-07 | 5.8790926E-08 | -8.0635248E-09 | -5.1428442E-10 | 8.133591E-11 | 0 |
| 18 | 3.6499297E-05 | -1.7597582E-05 | 2.5089308E-06 | -4.7273665E-08 | -2.5112525E-08 | 2.0854934E-09 |
| 19 | 5.2237753E-05 | -1.0934506E-05 | 7.079728E-08 | 3.2009024E-07 | -5.1935543E-08 | 2.8120416E-09 |
| 24 | 4.5789122E-05 | 2.5269551E-06 | -2.0669972E-06 | 3.0763884E-07 | -1.642582E-08 | 0 |
| 25 | 3.8941704E-05 | -3.6825566E-06 | -1.005171E-06 | 2.7284187E-07 | -1.9198067E-08 | 0 |
| 26 | 1.7579225E-05 | -2.1397499E-06 | -4.6178492E-08 | 3.4697513E-08 | -3.1458846E-09 | 9.5795117E-11 |
| 27 | 1.5119243E-05 | -3.2869655E-06 | 1.5689086E-07 | 2.3255693E-08 | -3.2946453E-09 | 1.2338311E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
