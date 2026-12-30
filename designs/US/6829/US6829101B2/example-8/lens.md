# Zoom lens, 11 elements, 6.40231 to 62.70041 mm, f/2.816 to 3.5941

- lens: US6829101B2/example-8
- source: US6829101B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.40231 to 62.70041
- f_number: 2.816 to 3.5941
- half_field_deg: 30.3 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 6.40231 to 62.70041 mm at f/2.816 to
3.5941, with a half field of 30.3 to 3.3 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.40231 | 2.816 | 30.3 | 1 | 23.39592 | 5.09544 | 3.97781 | 4.88211 |
| 2 | 19.90046 | 3.4764 | 10.3 | 13.05206 | 11.34386 | 0.97854 | 5.27566 | 7.70115 |
| 3 | 62.70041 | 3.5941 | 3.3 | 22.196 | 2.2 | 0.8 | 10.9099 | 2.24542 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.2089 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 30.6191 | 0.16 | air |  |
| 3 | 31.5515 | 6.15 | 1.497 / 81.54 | element 2 |
| 4 | -343.0695 | 0.15 | air |  |
| 5 | 25.6126 | 4.25 | 1.618 / 63.33 | element 3 |
| 6 | 94.3624 | d6 | air |  |
| 7 | 103.8659 | 1.1 | 1.883 / 40.76 | element 4 |
| 8 | 8.3426 | 4.2 | air |  |
| 9 | -22.5897 | 0.85 | 1.51823 / 58.9 | element 5 |
| 10 | 10.5805 | 3.55 | 1.84666 / 23.78 | element 6 |
| 11 | 63.1204 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.9669 | 3.5 | 1.618 / 63.33 | element 7, asphere |
| 14 | -9.6982 | 0.8 | 1.6935 / 53.21 | element 8 |
| 15 | -26.4073 | 0.2 | air |  |
| 16 | 11.3436 | 2.2 | 1.497 / 81.54 | element 9 |
| 17 | -40.9591 | 0.8 | 1.72047 / 34.71 | element 10 |
| 18 | 5.2191 | d18 | air |  |
| 19 | 9.9801 | 2.9 | 1.497 / 81.54 | element 11, asphere |
| 20 | -35.3067 | d20 | air | asphere |
| 21 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.1 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.9793 | 3.6708E-05 | 7.452E-08 | -4.0705E-09 | 0 |
| 19 | 0.4553 | -1.9995E-04 | -1.7051E-06 | 3.9508E-07 | -1.0605E-08 |
| 20 | 29.7493 | -5.3623E-05 | -5.1337E-06 | 7.9397E-07 | -1.7128E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.40231 | mm | 0.0256 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 19.90046 | mm | 0.0796 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 62.70041 | mm | 0.251 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
