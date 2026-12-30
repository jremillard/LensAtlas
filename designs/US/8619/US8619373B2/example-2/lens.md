# Zoom lens, 15 elements, 10.51 to 107.09 mm, f/3.37 to 5.94

- lens: US8619373B2/example-2
- source: US8619373B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.51 to 107.09
- f_number: 3.37 to 5.94
- half_field_deg: 40.33 to 4.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith,
and method for manufacturing zoom lens". It has 15 elements and 3 aspheric surfaces. The focal
length is 10.51 to 107.09 mm at f/3.37 to 5.94, with a half field of 40.33 to 4.45 degrees. The
table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d28 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.51 | 3.37 | 40.325 | 1.3 | 23.2 | 3.3465 | 10.8061 | 0.492098 |
| 2 | 26.88 | 4.55 | 17.055 | 14.1157 | 11.4527 | 1.9639 | 23.8111 | 0.490421 |
| 3 | 70 | 5.61 | 6.76 | 29.5282 | 5.5687 | 1.4352 | 34.7874 | 0.493715 |
| 4 | 107.09 | 5.94 | 4.445 | 34.6555 | 2.8 | 1.3 | 38.2526 | 0.500683 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.8992 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 37.8485 | 5.4 | 1.497 / 81.54 | element 2 |
| 3 | 455.0569 | 0.5 | air |  |
| 4 | 45.1853 | 3.21 | 1.6779 / 55.34 | element 3 |
| 5 | 200.0894 | d5 | air |  |
| 6 | 76.007 | 1.2 | 1.80139 / 45.45 | element 4 |
| 7 | 9.7908 | 4.58 | air | asphere |
| 8 | -28.426 | 0.85 | 1.788 / 47.37 | element 5 |
| 9 | 36.7782 | 0.3 | air |  |
| 10 | 21.7223 | 3.17 | 1.8081 / 22.76 | element 6 |
| 11 | -30.7063 | 0.61 | air |  |
| 12 | -19.7864 | 0.85 | 1.755 / 52.32 | element 7 |
| 13 | 946.9644 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 15.3993 | 2.61 | 1.603 / 65.44 | element 8 |
| 16 | -37.6383 | 0.1 | air |  |
| 17 | 19.0098 | 3.49 | 1.497 / 81.54 | element 9 |
| 18 | -19.0508 | 1.5 | 1.883 / 40.76 | element 10 |
| 19 | 47.494 | 1.62 | air |  |
| 20 | -16.0939 | 1 | 1.80139 / 45.45 | element 11 |
| 21 | -37.0133 | d21 | air | asphere |
| 22 | 18.5418 | 4 | 1.61881 / 63.85 | element 12 |
| 23 | -28.5379 | 0.86 | air | asphere |
| 24 | 67.2548 | 3 | 1.603 / 65.44 | element 13 |
| 25 | -13.3315 | 1.2 | 1.755 / 52.32 | element 14 |
| 26 | 13.0827 | 1.71 | air |  |
| 27 | 16.2368 | 3 | 1.5168 / 64.1 | element 15 |
| 28 | -110.0854 | d28 | air |  |
| 29 | infinity | 1 | 1.5168 / 64.12 |  |
| 30 | infinity | 1.5 | air |  |
| 31 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 32 | infinity | 0.4 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.1109 | -3.1862E-05 | -5.4887E-07 | 9.3504E-09 | -1.8962E-10 |
| 21 | 10 | -2.573E-05 | -7.916E-07 | 9.1322E-09 | -5.5758E-11 |
| 23 | 10 | 2.2123E-04 | 1.2734E-06 | -1.4347E-08 | 2.5712E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.51 | mm | 0.042 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.56 | mm | 0.0622 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 40.325 deg, position 1 | 8.5 | mm | 0.17 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 26.88 | mm | 0.108 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.56 | mm | 0.114 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 39.54 | mm | 0.158 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 107.09 | mm | 0.428 | printed | lens table of Example 2 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 43.01 | mm | 0.172 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
