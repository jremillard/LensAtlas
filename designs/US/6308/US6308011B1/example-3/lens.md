# Zoom lens, 7 elements, 5.31 to 15.48 mm, f/2.82

- lens: US6308011B1/example-3
- source: US6308011B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.31 to 15.48
- f_number: 2.82
- half_field_deg: 32.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographic apparatus having
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 5.31 to 15.48 mm at
f/2.82, with a half field of 32.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 5.31 | 2.82 | 32.05 | 16.32 | 3.13 | 4.028741 |
| 2 | 12.02 | not given | not given | 4.28 | 12.7 | 4.030653 |
| 3 | 15.48 | not given | not given | 2.16 | 17.63 | 4.022976 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.533 | 1.4 | 1.6935 / 53.2 | element 1 |
| 2 | 7.356 | 1.61 | air | asphere |
| 3 | 24.185 | 0.8 | 1.83481 / 42.7 | element 2 |
| 4 | 6.235 | 1.48 | air |  |
| 5 | 8.201 | 2.2 | 1.84666 / 23.8 | element 3 |
| 6 | 17.475 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 6.775 | 3.5 | 1.834 / 37.2 | element 4 |
| 9 | -35.043 | 0.14 | air |  |
| 10 | -16.513 | 1.9 | 1.84666 / 23.8 | element 5 |
| 11 | 6.452 | 1.13 | air |  |
| 12 | 8.6 | 2 | 1.6935 / 53.2 | element 6 |
| 13 | -39.95 | d13 | air | asphere |
| 14 | 12.4 | 1.4 | 1.51823 / 58.9 | element 7 |
| 15 | 119.143 | 0.65 | air |  |
| 16 | infinity | 3.44 | 1.51633 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.340169 | -1.33861E-04 | -1.36714E-06 | -7.05455E-08 | 7.88209E-10 |
| 13 | -54.8777 | 5.03052E-04 | 6.319E-07 | 2.78813E-06 | -1.45021E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.31 | mm | 0.0212 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.02 | mm | 0.0481 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 15.48 | mm | 0.0619 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent prints one F-number, 1:2.82, for the whole zoom range. At the middle and the
  long end no light would get through the edge of such a wide beam, so the number is taken for the
  short end only.
