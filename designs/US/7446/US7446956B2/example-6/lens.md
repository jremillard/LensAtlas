# Zoom lens, 7 elements, 4.81 to 17 mm, f/2.79 to 5.65

- lens: US7446956B2/example-6
- source: US7446956B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.81 to 17
- f_number: 2.79 to 5.65
- half_field_deg: 38.65 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 7 elements and 4 aspheric surfaces. The focal length is 4.81 to 17 mm
at f/2.79 to 5.65, with a half field of 38.65 to 11.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.81 | 2.79 | 38.65 | 15.89339 | 4.44648 | 0.519045 |
| 2 | 8.8 | not given | not given | 7.07705 | 9.14984 | 0.518919 |
| 3 | 17 | 5.65 | 11.95 | 1.9505 | 18.8159 | 0.518515 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67 | 1.1 | 1.8208 / 42.71 | element 1 |
| 2 | 4.8227 | 2.6 | air | asphere |
| 3 | 11.8932 | 1.75 | 1.9068 / 21.15 | element 2, asphere |
| 4 | 33.3246 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 5.5196 | 1.8 | 1.6935 / 53.22 | element 3, asphere |
| 7 | -91.2466 | 0.3 | air |  |
| 8 | 8.8018 | 1.6 | 1.883 / 40.77 | element 4 |
| 9 | -13.7085 | 0.6 | 2.0033 / 28.27 | element 5 |
| 10 | 3.9205 | 0.7 | air |  |
| 11 | 10.9202 | 1.3 | 1.59551 / 39.23 | element 6 |
| 12 | -54.5371 | d12 | air |  |
| 13 | 13.057 | 1.7 | 1.49782 / 82.56 | element 7, asphere |
| 14 | -95.7012 | 2.89606 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.85 | 2.4619E-04 | 5.6757E-06 | -2.2083E-07 | 2.8605E-09 |
| 3 | 0.83 | 3.0191E-05 | 0 | 0 | 0 |
| 6 | -0.6948 | 2.2123E-05 | 0 | 0 | 0 |
| 13 | 1.839 | -1.082E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.81 | mm | 0.0192 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.65 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 17 | mm | 0.068 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
