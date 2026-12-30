# Zoom lens, 16 elements, 16.5 to 131.33 mm, f/3.5 to 5.8

- lens: US7283311B2/table-2
- source: US7283311B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 131.33
- f_number: 3.5 to 5.8
- half_field_deg: 41.7 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 16 elements
and 3 aspheric surfaces. The focal length is 16.5 to 131.33 mm at f/3.5 to 5.8, with a half field of
41.7 to 6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 15, at the distance s15 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | s15 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 3.5 | 41.7 | 2.1 | 26.73 | 25.63 | 4.27 | 39.534199 |
| 2 | 50.1 | 4.9 | 15.6 | 33.56 | 10.45 | 9.35 | 2.19 | 62.599991 |
| 3 | 131.33 | 5.8 | 6.1 | 61.06 | 3.07 | 1.97 | 1.47 | 76.279275 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.682 | 2.2 | 1.84666 / 23.8 | element 1 |
| 2 | 75.992 | 0.25 | air |  |
| 3 | 78.391 | 7.7 | 1.497 / 81.6 | element 2 |
| 4 | -4570.944 | 0.2 | air |  |
| 5 | 62.352 | 5.46 | 1.7725 / 49.6 | element 3 |
| 6 | 161.088 | d6 | air |  |
| 7 | 115.906 | 0.1 | 1.527 / 43.7 | element 4, asphere |
| 8 | 67.072 | 1.1 | 1.83481 / 42.7 | element 5 |
| 9 | 12.527 | 7.23 | air |  |
| 10 | -34.164 | 1.5 | 1.83481 / 42.7 | element 6 |
| 11 | 81.139 | 0.11 | air |  |
| 12 | 34.699 | 4.78 | 1.84666 / 23.8 | element 7 |
| 13 | -30.34 | 0.63 | air |  |
| 14 | -24.084 | 2.44 | 1.79936 / 45.6 | element 8 |
| 15 | -137.36 | d15 | air |  |
| 16 | 19.085 | 3.97 | 1.487 / 70.2 | element 9 |
| 17 | -54.588 | 0.5 | air |  |
| 18 | 25.073 | 3.26 | 1.48755 / 70.3 | element 10, asphere |
| 19 | -27.145 | 1.2 | 1.83243 / 38 | element 11 |
| 20 | 121.546 | 1 | air |  |
| 21 | -50.404 | 1.8 | 1.78523 / 32.9 | element 12 |
| 22 | -14.753 | 0.9 | 1.804 / 46.6 | element 13 |
| 23 | 88.783 | d23 | air |  |
| 24 | 46.867 | 4.93 | 1.49001 / 82.1 | element 14 |
| 25 | -22.237 | 0.5 | air |  |
| 26 | 819.574 | 2.3 | 1.60547 / 41.8 | element 15, asphere |
| 27 | -40.146 | 0 | air |  |
| 28 | -40.271 | 1 | 1.84699 / 23.8 | element 16 |
| 29 | -633.719 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 2.2966E-05 | -4.7132E-08 | 5.99E-11 |
| 18 | 0 | -2.1485E-06 | 0 | 0 |
| 26 | 0 | -3.9778E-05 | -7.7766E-08 | -5.7543E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.53 | mm | 0.158 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 50.1 | mm | 0.2 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.6 | mm | 0.25 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 131.33 | mm | 0.525 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.31 | mm | 0.305 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts it 1.1 in front of surface 16.
