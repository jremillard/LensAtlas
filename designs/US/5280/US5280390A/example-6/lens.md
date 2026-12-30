# Zoom lens, 8 elements, 25.8 to 48.7 mm, f/3.9 to 7.3

- lens: US5280390A/example-6
- source: US5280390A
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.8 to 48.7
- f_number: 3.9 to 7.3
- half_field_deg: 40 to 24.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 25.8 to 48.7 mm at f/3.9 to 7.3, with a half field of 40 to
24.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.1475 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 25.8 | 3.9 | 40 | 9.5 | 8.903668 |
| 2 | 48.7 | 7.3 | 24.4 | 1.967 | 39.086796 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 876.511 | 1.6 | 1.6935 / 53.2 | element 1 |
| 2 | 10.223 | 3.248 | air | asphere |
| 3 | 17.37 | 5 | 1.66998 / 39.3 | element 2 |
| 4 | -601.805 | 4.462 | air |  |
| 5 | 23.359 | 3.738 | 1.48749 / 70.2 | element 3 |
| 6 | -9.076 | 1.4 | 1.84666 / 23.8 | element 4 |
| 7 | -13.008 | 2.295 | air |  |
| 8 | -17.208 | 1.4 | 1.58913 / 61.2 | element 5 |
| 9 | -13.818 | d9 | air | asphere |
| 10 | -19.603 | 2.521 | 1.80518 / 25.4 | element 6 |
| 11 | -13.686 | 3.508 | air |  |
| 12 | -11.315 | 1.35 | 1.834 / 37.2 | element 7 |
| 13 | -19.287 | 1.078 | air |  |
| 14 | -15.881 | 1.4 | 1.834 / 37.2 | element 8 |
| 15 | -48.825 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.7374444E-05 | 1.2436375E-07 | 1.0596746E-09 |
| 9 | 0 | 6.5104624E-05 | 6.0185736E-07 | -6.2908577E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.8 | mm | 0.103 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.9 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 48.7 | mm | 0.195 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.08 | mm | 0.156 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the cemented lens and the positive lens of the second half
  of the first group.
