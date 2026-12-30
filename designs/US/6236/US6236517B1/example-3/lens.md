# Zoom lens, 12 elements, 28.85 to 101 mm, f/3.3 to 9

- lens: US6236517B1/example-3
- source: US6236517B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.85 to 101
- f_number: 3.3 to 9
- half_field_deg: 36.85 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 28.85 to 101 mm at f/3.3 to 9, with a half field of 36.85 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d10 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.85 | 3.3 | 36.85 | 1.23 | 8.73 | 0.79 | 10.75 | 7.295796 |
| 2 | 53.98 | not given | not given | 2.21 | 4.75 | 4.84 | 4.72 | 25.875035 |
| 3 | 101 | 9 | 12.1 | 5.15 | 0.81 | 8.26 | 0.85 | 55.335138 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 424.11 | 2.4 | 1.51633 / 64.2 | element 1 |
| 2 | -60.06 | d2 | air |  |
| 3 | -38.54 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 19.56 | 1.35 | air |  |
| 5 | 21.49 | 2.9 | 1.84665 / 23.8 | element 3 |
| 6 | 176.01 | d6 | air |  |
| 7 | 15.65 | 0.9 | 1.84665 / 23.8 | element 4 |
| 8 | 11.27 | 4.5 | 1.48749 / 70.2 | element 5 |
| 9 | -21.44 | 0.9 | 1.84665 / 23.8 | element 6 |
| 10 | -29.88 | d10 | air |  |
| 11 | infinity | 3 | air | stop |
| 12 | -24.67 | 2.55 | 1.80518 / 25.4 | element 7, asphere |
| 13 | -47.29 | 0.5 | air |  |
| 14 | -36.54 | 1 | 1.65159 / 58.5 | element 8 |
| 15 | 155.75 | 5.8 | 1.77249 / 49.6 | element 9 |
| 16 | -14.23 | d16 | air | asphere |
| 17 | -28.76 | 2.3 | 1.84665 / 23.8 | element 10 |
| 18 | -20.2 | 0.3 | air |  |
| 19 | -25.76 | 1.3 | 1.69679 / 55.5 | element 11 |
| 20 | -80.69 | 3.51 | air |  |
| 21 | -18.83 | 1.5 | 1.77249 / 49.6 | element 12 |
| 22 | 431.9 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 4.963 | -6.074E-05 | -3.607E-07 | -3.331E-09 |
| 16 | -2.664 | -1.127E-04 | 1.634E-07 | -1.376E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.85 | mm | 0.115 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 53.98 | mm | 0.216 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 12, A8. The table of this example prints 3.331E-09. The patent prints
  the same digits in another place as -3.331E-09. With that the blur on the axis is about 4 times
  smaller, and over the field about 3 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
