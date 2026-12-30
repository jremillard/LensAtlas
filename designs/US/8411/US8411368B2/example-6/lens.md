# Zoom lens, 16 elements, 7.2 to 13.602 mm, f/4.05

- lens: US8411368B2/example-6
- source: US8411368B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 13.602
- f_number: 4.05
- half_field_deg: 59.03 to 29.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements and 3 aspheric surfaces. The focal length is 7.2 to
13.602 mm at f/4.05, with a half field of 59.03 to 29.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 | d22 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.2003 | 4.05093 | 59.03 | 5.9699 | 19.3861 | 3.1202 | 1.621 | 3.5241 | 15.375999 |
| 2 | 9.8961 | 4.05037 | 29.515 | 5.7466 | 9.6612 | 2.4786 | 1.5 | 8.3145 | 15.376901 |
| 3 | 13.6021 | 4.0508 | 29.515 | 5.9541 | 2.512 | 1.35 | 1.5 | 14.4689 | 15.376835 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.0652 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 20.0993 | 6.1365 | air |  |
| 3 | 25.333 | 2 | 1.8047 / 41 | element 2 |
| 4 | 15.8623 | 6.742 | air |  |
| 5 | 30.9299 | 1.2 | 1.8042 / 46.5 | element 3 |
| 6 | 14.2109 | d6 | air | asphere |
| 7 | 129.6623 | 1.2 | 1.5616 / 63.9 | element 4 |
| 8 | 17.5257 | 1.0124 | air |  |
| 9 | 18.3667 | 3.3449 | 1.83985 / 24.9 | element 5 |
| 10 | 38.3883 | d10 | air |  |
| 11 | 33.5055 | 3.3869 | 1.66992 / 31.2 | element 6, asphere |
| 12 | -7.4366 | 0.7 | 1.75455 / 31.9 | element 7 |
| 13 | -47.1613 | 3.2969 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 209.924 | 0.7 | 1.84666 / 23.8 | element 8 |
| 16 | 18.0221 | 2.7047 | 1.54169 / 48.2 | element 9 |
| 17 | -14.5745 | 1.1821 | air |  |
| 18 | -8.4946 | 0.8 | 1.52388 / 60.3 | element 10 |
| 19 | 45.9105 | 3.5321 | 1.497 / 81.6 | element 11 |
| 20 | -11.5969 | 0.2 | air |  |
| 21 | 40.1346 | 2.7562 | 1.497 / 81.6 | element 12 |
| 22 | -23.3042 | d22 | air |  |
| 23 | 28.1753 | 0.8 | 1.8042 / 46.5 | element 13 |
| 24 | 20.4184 | d24 | air |  |
| 25 | 133.5887 | 1.2881 | 1.497 / 81.6 | element 14 |
| 26 | -326.4643 | 1 | 1.7086 / 30.1 | element 15 |
| 27 | 26.6473 | 0.7455 | air |  |
| 28 | 48.4636 | 2.8299 | 1.525 / 70.3 | element 16 |
| 29 | -26.3934 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -4.18853E-05 | -7.54669E-08 | -2.74114E-09 | 1.97572E-11 | -7.82285E-14 |
| 11 | 0 | 1.15782E-05 | 1.00411E-06 | 2.90105E-09 | 0 | 0 |
| 29 | 0 | 5.10029E-05 | 4.63941E-07 | -5.18498E-09 | 4.22156E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2003 | mm | 0.0288 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.37564 | mm | 0.0615 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 59.03 deg, position 1 | 10.815 | mm | 0.216 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 9.8961 | mm | 0.0396 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.37648 | mm | 0.0615 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 13.6021 | mm | 0.0544 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.37629 | mm | 0.0615 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
