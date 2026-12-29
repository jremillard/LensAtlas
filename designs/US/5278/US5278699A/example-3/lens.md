# Zoom lens, 8 elements, 36.1 to 68 mm, f/4.4 to 8.3

- lens: US5278699A/example-3
- source: US5278699A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 68
- f_number: 4.4 to 8.3
- half_field_deg: 30.3 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 36.1 to 68 mm at f/4.4 to 8.3, with a half field of 30.3 to
17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36.1 | 4.4 | 30.3 | 8.6 | 9.999211 |
| 2 | 50 | 6.2 | 23.1 | 5.67 | 21.268615 |
| 3 | 68 | 8.3 | 17.5 | 3.66 | 35.84191 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.554 | 1.91 | 1.48749 / 70.2 | element 1 |
| 2 | 30.328 | 1.36 | air |  |
| 3 | -14.876 | 1.39 | 1.834 / 37.2 | element 2 |
| 4 | -57.405 | 1.65 | air |  |
| 5 | -92.253 | 2.27 | 1.58913 / 61.2 | element 3, asphere |
| 6 | -16.453 | 0.1 | air |  |
| 7 | 73.857 | 2.86 | 1.51454 / 54.7 | element 4 |
| 8 | -7.967 | 1.49 | 1.834 / 37.2 | element 5 |
| 9 | -12.334 | d9 | air |  |
| 10 | -33.816 | 2.68 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -16.114 | 1.89 | air |  |
| 12 | -12.069 | 1.33 | 1.48749 / 70.2 | element 7 |
| 13 | -37.534 | 2.95 | air |  |
| 14 | -10.954 | 1.42 | 1.83481 / 42.7 | element 8 |
| 15 | -32.374 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.2927814E-05 | 6.9987984E-07 | -6.8925287E-08 | 2.3745056E-09 |
| 10 | 0 | 7.2478854E-05 | 1.8865377E-07 | 5.4614578E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.97 | mm | 0.0399 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.2 | mm | 0.0848 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.75 | mm | 0.143 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
