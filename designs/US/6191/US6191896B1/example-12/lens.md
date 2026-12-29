# Zoom lens, 6 elements, 6.05 to 17.89 mm, f/2.85 to 4.89

- lens: US6191896B1/example-12
- source: US6191896B1
- example: Example 12, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.05 to 17.89
- f_number: 2.85 to 4.89
- half_field_deg: 27.9 to 10.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 2 aspheric surfaces. The focal length is 6.05 to 17.89 mm at f/2.85 to
4.89, with a half field of 27.9 to 10.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.05 | 2.85 | 27.9 | 13.77 | 1.86 | 5.44 | 1.000594 |
| 2 | 11.5 | not given | not given | 4.34 | 1.13 | 10.59 | 1.007853 |
| 3 | 17.89 | 4.89 | 10.15 | 0.8 | 0.8 | 16.47 | 1.01053 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.419 | 1.3 | 1.72874 / 49.2 | element 1, asphere |
| 2 | 5.808 | 0.93 | air |  |
| 3 | 7.198 | 1.8 | 1.84803 / 24.1 | element 2 |
| 4 | 13 | d4 | air |  |
| 5 | 6.267 | 2.2 | 1.685748 / 56 | element 3 |
| 6 | -43.246 | 0.8 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | -7.776 | 1.5 | 1.846659 / 23.8 | element 4 |
| 9 | 65.507 | d9 | air |  |
| 10 | 8.656 | 2 | 1.583126 / 59.4 | element 5 |
| 11 | -23.048 | d11 | air | asphere |
| 12 | 25.7 | 1.5 | 1.847 / 23.8 | element 6 |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | 3 | 1.51633 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.6303E-04 | 2.55415E-06 | -5.31262E-08 | 7.90668E-10 |
| 11 | 0 | 1.38834E-03 | -7.79295E-05 | 3.03118E-05 | -2.9898E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 17.89 | mm | 0.0716 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
