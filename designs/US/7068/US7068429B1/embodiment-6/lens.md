# Zoom lens, 12 elements, 6.34 to 17.92 mm, f/3.59 to 3.8

- lens: US7068429B1/embodiment-6
- source: US7068429B1
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.34 to 17.92
- f_number: 3.59 to 3.8
- half_field_deg: 30.7 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system with a vibration correction
function and imaging device using the zoom optical system". It has 12 elements and 4 aspheric
surfaces. The focal length is 6.34 to 17.92 mm at f/3.59 to 3.8, with a half field of 30.7 to 10.8
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 6.34 | 3.59 | 30.7 | 1 | 13.08 | 1.5 | -0.055894 |
| 2 | 17.92 | 3.8 | 10.8 | 8.76 | 2.07 | 4.75 | -0.055911 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -210.4513 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 15 | 2.53 | air |  |
| 3 | infinity | 9.5 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 148.6067 | 3 | 1.62041 / 60.3 | element 2 |
| 6 | -21.0223 | 0.1 | air |  |
| 7 | 19.6976 | 2.78 | 1.72916 / 54.7 | element 3 |
| 8 | -56.3549 | d8 | air |  |
| 9 | -34.3434 | 0.6 | 1.883 / 40.8 | element 4 |
| 10 | 9.1343 | 1.21 | air |  |
| 11 | -18.0172 | 0.61 | 1.51742 / 52.4 | element 5 |
| 12 | 9.1052 | 1.84 | 1.84666 / 23.8 | element 6 |
| 13 | -719.5239 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 7.2209 | 1.5 | 1.68893 / 31.1 | element 7, asphere |
| 16 | -37.2382 | 1.74 | air | asphere |
| 17 | 8.6727 | 2.06 | 1.5168 / 64.2 | element 8 |
| 18 | -19.4659 | 0.6 | 1.92286 / 18.9 | element 9 |
| 19 | 5.1941 | d19 | air |  |
| 20 | 9.0407 | 0.6 | 1.92286 / 18.9 | element 10 |
| 21 | 7.2154 | 2.56 | 1.51823 / 59 | element 11 |
| 22 | -30.8714 | 2 | air |  |
| 23 | -10.2242 | 1.3 | 1.56865 / 58.6 | element 12, asphere |
| 24 | -8.1092 | 6.51 | air | asphere |
| 25 | infinity | 1 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.4866424 | -7.9521034E-06 | 1.7779858E-07 | 5.4449091E-07 | -4.3758959E-09 |
| 16 | 0.0000861999999999 | 1.5422841E-04 | 9.8980302E-07 | 3.0664117E-07 | 1.1749924E-08 |
| 23 | -0.1119953 | 3.1736049E-04 | 8.4828353E-06 | 7.1283707E-08 | 9.7890431E-09 |
| 24 | -0.7163253 | 6.0984466E-04 | 2.1572691E-06 | 7.2392684E-07 | -1.9844671E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.34 | mm | 0.0254 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 17.92 | mm | 0.0717 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
