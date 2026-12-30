# Zoom lens, 17 elements, 18.5 to 137.1 mm, f/3.37 to 5.87

- lens: US11635603B2/example-4
- source: US11635603B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 137.1
- f_number: 3.37 to 5.87
- half_field_deg: 39 to 5.725
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus
and manufacturing method for variable power optical system". It has 17 elements and 3 aspheric
surfaces. The focal length is 18.5 to 137.1 mm at f/3.37 to 5.87, with a half field of 39 to 5.725
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.37 | 39 | 1.5 | 2.962 | 26.115 | 2.5 | 11.306 | 38.111608 |
| 2 | 69.8 | 5.35 | 11.135 | 28.674 | 4.304 | 7.463 | 7.495 | 6.311 | 70.711311 |
| 3 | 137.1 | 5.87 | 5.725 | 46.349 | 7.318 | 3 | 8.806 | 5 | 77.951616 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.5586 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 76.5672 | 8.1 | 1.59319 / 67.9 | element 2 |
| 3 | -193.1433 | 0.1 | air |  |
| 4 | 62.9929 | 4.369 | 1.816 / 46.62 | element 3 |
| 5 | 135.2434 | d5 | air |  |
| 6 | 200 | 0.15 | 1.55389 / 38.23 | element 4, asphere |
| 7 | 264.2433 | 1.2 | 1.772499 / 49.61 | element 5 |
| 8 | 14.5524 | 6.639 | air |  |
| 9 | -55.996 | 1 | 1.882997 / 40.76 | element 6 |
| 10 | 70.0778 | 1.368 | air |  |
| 11 | 34.2278 | 4.994 | 1.84666 / 23.78 | element 7 |
| 12 | -40.2215 | d12 | air |  |
| 13 | -38 | 1 | 1.816 / 46.62 | element 8, asphere |
| 14 | 73.1158 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 31.3375 | 1 | 2.00069 / 25.45 | element 9 |
| 17 | 17.5382 | 4.02 | 1.696797 / 55.52 | element 10 |
| 18 | -45.2689 | 0.1 | air |  |
| 19 | 25.2062 | 3.378 | 1.530784 / 53.99 | element 11 |
| 20 | -50.1174 | 1 | 1.90265 / 35.7 | element 12 |
| 21 | 221.7499 | d21 | air |  |
| 22 | -49.6292 | 1 | 1.729157 / 54.66 | element 13, asphere |
| 23 | 14.207 | 2.838 | 1.85026 / 32.35 | element 14 |
| 24 | 37.8185 | d24 | air |  |
| 25 | -987.2356 | 4.223 | 1.49782 / 82.51 | element 15 |
| 26 | -22.622 | 0.1 | air |  |
| 27 | 42.2054 | 7.527 | 1.48749 / 70.4 | element 16 |
| 28 | -17.4688 | 1.301 | 1.882997 / 40.76 | element 17 |
| 29 | -69.1566 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 21.2541 | 2.73433E-06 | -3.40694E-08 | 8.73889E-11 | -1.04437E-13 |
| 13 | -0.9881 | 1.07136E-06 | 1.3611E-08 | 9.05198E-11 | -2.63445E-13 |
| 22 | -0.4236 | 2.56475E-06 | -5.34939E-09 | 1.12941E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 69.8 | mm | 0.279 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 137.1 | mm | 0.548 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.11 | mm | 0.15244 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 70.71 | mm | 0.28284 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.95 | mm | 0.3118 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.0 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
