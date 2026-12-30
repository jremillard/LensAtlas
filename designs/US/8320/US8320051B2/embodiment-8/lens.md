# Zoom lens, 11 elements, 6.504 to 24.511 mm, f/3.64 to 6.11

- lens: US8320051B2/embodiment-8
- source: US8320051B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.504 to 24.511
- f_number: 3.64 to 6.11
- half_field_deg: 33.62 to 8.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 8 aspheric surfaces. The focal length is 6.504 to 24.511 mm at f/3.64 to
6.11, with a half field of 33.62 to 8.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.5037 | 3.64192 | 33.618 | 0.5 | 8.3986 | 8.6584 | 1.2834 | 2.605147 |
| 2 | 12.6249 | 4.09047 | 16.809 | 4.8482 | 4.0504 | 5.7544 | 4.1873 | 2.609238 |
| 3 | 24.5107 | 6.10732 | 8.4045 | 8.1986 | 0.7 | 3.1926 | 6.7491 | 2.652813 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.5092 | 0.52 | 1.92084 / 22.9 | element 1 |
| 2 | 8.3044 | 2.83 | air |  |
| 3 | infinity | 8.6 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 14.2509 | 2.7184 | 1.61255 / 60.7 | element 2, asphere |
| 6 | -15.6608 | d6 | air | asphere |
| 7 | -27.8521 | 0.4 | 1.883 / 40.8 | element 3 |
| 8 | 9.7482 | 1.0539 | air |  |
| 9 | -13.8199 | 0.4 | 1.75535 / 50.3 | element 4 |
| 10 | 10.5631 | 0.9902 | 1.94595 / 18 | element 5 |
| 11 | 89.0088 | d11 | air |  |
| 12 | 8.57 | 0.7 | 1.6074 / 27 | element 6, asphere |
| 13 | 7.84 | 0.7 | air |  |
| 14 | 10.7461 | 1.2 | 1.5441 / 56.1 | element 7 |
| 15 | -42.4541 | 0.3 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 7.3949 | 2.9719 | 1.497 / 81.6 | element 8, asphere |
| 18 | -10.3949 | 0.3041 | air |  |
| 19 | 351.4498 | 0.6 | 1.6074 / 27 | element 9, asphere |
| 20 | 10.7098 | d20 | air | asphere |
| 21 | infinity | 0.4 | 1.90331 / 28.6 | element 10 |
| 22 | 17.005 | 5.4552 | air |  |
| 23 | 7.0203 | 1.9804 | 1.5441 / 56.1 | element 11, asphere |
| 24 | 12.5048 | 4.4415 | air | asphere |
| 25 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.45356E-04 | 6.00023E-06 | -1.82799E-07 | 2.23415E-09 | 0 |
| 6 | 0 | -7.81843E-05 | 7.59466E-06 | -2.52496E-07 | 3.40061E-09 | 0 |
| 12 | -1.11379 | 1.82841E-04 | -4.60969E-05 | 9.81313E-06 | -9.1101E-07 | 3.09544E-08 |
| 17 | 0 | -3.9746E-05 | -2.39801E-05 | -3.10451E-07 | 1.15424E-09 | 0 |
| 19 | 0 | -1.61975E-03 | 2.22811E-04 | -1.19271E-05 | 2.81182E-07 | 0 |
| 20 | 0 | -8.60357E-04 | 2.42245E-04 | -1.32293E-05 | 2.51915E-07 | 0 |
| 23 | 0 | -1.54234E-03 | 6.91374E-05 | -3.65492E-06 | 3.45697E-08 | 0 |
| 24 | 0 | -2.08667E-03 | 1.2493E-04 | -6.70979E-06 | 1.08204E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5037 | mm | 0.026 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.60547 | mm | 0.0104 | printed | lens table of Embodiment 8 in text.md |
| ih_1 | image height of the chief ray, magnitude | 33.618 deg, position 1 | 3.8 | mm | 0.076 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 12.6249 | mm | 0.0505 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.60982 | mm | 0.0104 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 24.5107 | mm | 0.098 | printed | lens table of Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.65391 | mm | 0.0123 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
