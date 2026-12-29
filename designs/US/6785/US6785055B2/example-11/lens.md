# Zoom lens, 11 elements, 44 to 32.5 mm, f/2.95 to 3

- lens: US6785055B2/example-11
- source: US6785055B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 44 to 32.5
- f_number: 2.95 to 3
- half_field_deg: 16.8 to 22.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 44 to 32.5 mm at f/2.95 to 3, with a half field of 16.8 to
22.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d13 | d19 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 44 | 2.95 | 16.8 | 13 | 3 | 25 | 18.2 | 10 | 0.552723 |
| 2 | 38 | 2.98 | 19.3 | 15.683 | 9.356 | 15.96 | 23.2 | 5 | 0.553189 |
| 3 | 32.5 | 3 | 22.3 | 24.208 | 9.229 | 7.563 | 27.2 | 1 | 0.553051 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.205 | 4 | 1.5251 / 56.38 | element 1 |
| 2 | 22.403 | d2 | air | asphere |
| 3 | -40.685 | 1.8 | 1.71736 / 29.5 | element 2 |
| 4 | 83.082 | 1.8 | air |  |
| 5 | 96.998 | 8.5 | 1.7725 / 49.77 | element 3 |
| 6 | -47.067 | d6 | air |  |
| 7 | 53.655 | 5.2 | 1.805 / 40.97 | element 4 |
| 8 | -670.758 | d8 | air |  |
| 9 | 9149.131 | 1.4 | 1.62041 / 60.29 | element 5 |
| 10 | 24.351 | 1.8 | air |  |
| 11 | infinity | 0.3 | air | stop |
| 12 | 29.176 | 2.8 | 1.80518 / 25.43 | element 6 |
| 13 | 66.529 | d13 | air |  |
| 14 | -122.854 | 6.7 | 1.497 / 81.61 | element 7 |
| 15 | -26.507 | 1.2 | air |  |
| 16 | -26.625 | 1.9 | 1.71736 / 29.5 | element 8 |
| 17 | 151.055 | 3 | air |  |
| 18 | -1224.56 | 7 | 1.497 / 81.61 | element 9 |
| 19 | -36.846 | d19 | air |  |
| 20 | 154.012 | 7 | 1.497 / 81.61 | element 10 |
| 21 | -71.853 | 0.2 | air |  |
| 22 | 55.199 | 6 | 1.497 / 81.61 | element 11 |
| 23 | 471.091 | 27.2 | air |  |
| 24 | infinity | 26 | 1.5168 / 64.2 |  |
| 25 | infinity | 5 | air |  |
| 26 | infinity | 3 | 1.50847 / 61.19 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.7 | 2.453E-06 | 3.2006E-09 | -4.3579E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44 | mm | 0.176 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.555 | mm | 0.022 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 38 | mm | 0.152 | printed | lens table of Example 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.555 | mm | 0.019 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 32.5 | mm | 0.13 | printed | lens table of Example 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.555 | mm | 0.0163 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
