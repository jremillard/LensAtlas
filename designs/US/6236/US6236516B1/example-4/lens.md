# Zoom lens, 13 elements, 29 to 100.53 mm, f/3.45 to 4.65

- lens: US6236516B1/example-4
- source: US6236516B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 100.53
- f_number: 3.45 to 4.65
- half_field_deg: 36.75 to 12.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 13 elements and 2 aspheric surfaces. The focal length is 29 to 100.53 mm at f/3.45 to
4.65, with a half field of 36.75 to 12.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d15 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.45 | 36.75 | 0.5 | 2.06 | 14.02 | 10.23 | 41.925356 |
| 2 | 49.99 | not given | not given | 11.41 | 3.46 | 7.5 | 8.37 | 54.682162 |
| 3 | 100.53 | 4.65 | 12.15 | 26.87 | 5.33 | 1.65 | 7.18 | 65.612746 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.805 | 1.7 | 1.846659 / 23.8 | element 1 |
| 2 | 42.561 | 7.99 | 1.696797 / 55.5 | element 2 |
| 3 | 170.878 | 0.1 | air |  |
| 4 | 56.638 | 4.92 | 1.696797 / 55.5 | element 3 |
| 5 | 179.665 | d5 | air |  |
| 6 | 68.405 | 1.5 | 1.804 / 46.6 | element 4, asphere |
| 7 | 16.581 | 4.65 | air |  |
| 8 | 1611.036 | 1.55 | 1.805181 / 25.4 | element 5 |
| 9 | -120.905 | d9 | air |  |
| 10 | -51.179 | 1 | 1.804 / 46.6 | element 6 |
| 11 | 25.714 | 0.45 | air |  |
| 12 | 23.01 | 2.93 | 1.805181 / 25.4 | element 7 |
| 13 | -127.838 | 0.73 | air |  |
| 14 | -35.068 | 0.8 | 1.772499 / 49.6 | element 8 |
| 15 | 174.407 | d15 | air |  |
| 16 | infinity | 0.3 | air | stop |
| 17 | 211.934 | 1.55 | 1.603112 / 60.7 | element 9 |
| 18 | -96.893 | 0.22 | air |  |
| 19 | 22.077 | 4.88 | 1.696797 / 55.5 | element 10 |
| 20 | -37.091 | 0.37 | air |  |
| 21 | -26.587 | 3.94 | 1.800999 / 35 | element 11 |
| 22 | 132.289 | d22 | air |  |
| 23 | 67.196 | 5.9 | 1.583126 / 59.4 | element 12 |
| 24 | -19.777 | 3.56 | air | asphere |
| 25 | -13.582 | 1.29 | 1.805181 / 25.4 | element 13 |
| 26 | -20.431 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.40664E-06 | -2.16669E-09 | 6.2348E-12 | 0 |
| 24 | 0 | 3.84723E-06 | -3.92884E-08 | 3.96369E-10 | -4.61841E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 49.99 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 100.53 | mm | 0.402 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
