# Zoom lens, 15 elements, 28.8 to 193.998 mm, f/2.9

- lens: US6055114A/example-16
- source: US6055114A
- example: Example 16, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 193.998
- f_number: 2.9
- half_field_deg: 38.12 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 15 elements and
2 aspheric surfaces. The focal length is 28.8 to 193.998 mm at f/2.9, with a half field of 38.12 to
6.17 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.7999 | 2.9 | 38.125 | 1.5 | 8.2407 | 43.0788 | 22.6609 | 52.627666 |
| 2 | 69.9997 | 2.9 | 16.65 | 27.1463 | 10.0787 | 17.888 | 8.8857 | 80.203209 |
| 3 | 139.999 | 2.9 | 8.515 | 48.4908 | 10.6787 | 7.2001 | 3.7274 | 94.443495 |
| 4 | 193.998 | 2.9 | 6.17 | 56.9003 | 11.2787 | 1.75 | 1.7 | 97.460233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.8022 | 1.5 | 1.92286 / 20.88 | element 1 |
| 2 | 79.4173 | 1 | air |  |
| 3 | 79.0424 | 10.73 | 1.603 / 65.42 | element 2 |
| 4 | -701.5145 | 0.1 | air |  |
| 5 | 76.7245 | 4.33 | 1.6516 / 58.44 | element 3 |
| 6 | 127.3222 | d6 | air |  |
| 7 | 182.6349 | 1.2 | 1.8042 / 46.51 | element 4, asphere |
| 8 | 30.245 | 8.06 | air |  |
| 9 | -219.8733 | 0.9 | 1.7725 / 49.61 | element 5 |
| 10 | 46.8071 | 4.36 | 1.84666 / 23.83 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | -42.8771 | 1 | 1.6228 / 56.93 | element 7 |
| 13 | 54.7586 | 6.03 | 1.84666 / 23.83 | element 8 |
| 14 | 268.8082 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 94.9355 | 3.94 | 1.49782 / 82.52 | element 9 |
| 17 | -208.769 | 0.1 | air |  |
| 18 | 50.5793 | 9.22 | 1.49782 / 82.52 | element 10 |
| 19 | -55.678 | 1 | 1.834 / 37.35 | element 11 |
| 20 | 3712.9134 | d20 | air |  |
| 21 | 240.6326 | 7.85 | 1.7433 / 49.23 | element 12, asphere |
| 22 | -93.7463 | 4.41 | air |  |
| 23 | 118.8725 | 9.58 | 1.48749 / 70.45 | element 13 |
| 24 | -42.3887 | 0.1 | air |  |
| 25 | -158.9909 | 7 | 1.834 / 37.35 | element 14 |
| 26 | 46.9155 | 4.3 | air |  |
| 27 | 269.8997 | 3.5 | 1.8042 / 46.51 | element 15 |
| 28 | -113.185 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -5.2993 | 5.73421E-07 | -9.28161E-10 | 1.88381E-12 | -1.29468E-15 |
| 21 | 7.7601 | -4.85424E-06 | -1.26065E-09 | -2.95632E-13 | -2.74874E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7999 | mm | 0.115 | printed | lens table of Example 16 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.6277 | mm | 0.211 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 69.9997 | mm | 0.28 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 139.999 | mm | 0.56 | printed | lens table of Example 16 in text.md |
| f_4 | focal length | position 4 | 193.998 | mm | 0.776 | printed | lens table of Example 16 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 80.2031 | mm | 0.321 | printed | lens table of Example 16 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 94.4433 | mm | 0.378 | printed | lens table of Example 16 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 97.4598 | mm | 0.39 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the aperture stop is between the third and the fourth lens group and
  moves with the fourth.
