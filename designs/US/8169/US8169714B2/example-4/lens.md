# Zoom lens, 11 elements, 11.22 to 21.56 mm, f/4.08 to 5.77

- lens: US8169714B2/example-4
- source: US8169714B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.22 to 21.56
- f_number: 4.08 to 5.77
- half_field_deg: 46.7 to 26.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens system and image pickup
apparatus using the same". It has 11 elements and 5 aspheric surfaces. The focal length is 11.22 to
21.56 mm at f/4.08 to 5.77, with a half field of 46.7 to 26.95 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d20 |
|---|---|---|---|---|---|
| 1 | 11.22 | 4.08 | 46.7 | 19.666 | 22.091 |
| 2 | 21.56 | 5.77 | 26.95 | 2.232 | 36.962 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 338.104 | 2.5 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 9.461 | 6.184 | air | asphere |
| 3 | -28.653 | 1.9 | 1.5831 / 59.38 | element 2 |
| 4 | 189.462 | 1 | air | asphere |
| 5 | 21.356 | 3.192 | 1.8052 / 25.42 | element 3 |
| 6 | 198.383 | d6 | air |  |
| 7 | 379.117 | 1.94 | 1.5532 / 52.41 | element 4 |
| 8 | -37.974 | 3.35 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 15.17 | 2.291 | 1.7863 / 41.57 | element 5 |
| 11 | 378.434 | 0.2 | air |  |
| 12 | 147.91 | 3.435 | 1.4875 / 70.23 | element 6 |
| 13 | -32.72 | 0.9 | 1.9037 / 31.32 | element 7 |
| 14 | 14.723 | 5.985 | 1.497 / 81.54 | element 8 |
| 15 | -23.347 | 0.2 | air |  |
| 16 | -204.418 | 3.726 | 1.6129 / 37 | element 9 |
| 17 | -9.998 | 1.1 | 1.883 / 40.76 | element 10 |
| 18 | 20.819 | 0.486 | air |  |
| 19 | 19.506 | 5.2 | 1.5825 / 59.32 | element 11, asphere |
| 20 | -15.903 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 563.78 | 5.709E-05 | -3.634E-07 | 1.208E-09 | -1.767E-12 | 0 |
| 2 | -0.435 | -4.103E-05 | 7.551E-08 | -1.168E-08 | 3.84E-11 | -3.73E-13 |
| 4 | 0 | 8.548E-05 | 3.413E-07 | -1.992E-10 | 4.11E-11 | 0 |
| 19 | 0 | -7.166E-05 | 3.633E-07 | -2.984E-09 | 2.245E-11 | 0 |
| 20 | -0.779 | -1.003E-05 | -1.344E-07 | 2.677E-09 | -1.595E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.22 | mm | 0.0449 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.091 | mm | 0.0884 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.7 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 21.56 | mm | 0.0862 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.962 | mm | 0.148 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.95 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
