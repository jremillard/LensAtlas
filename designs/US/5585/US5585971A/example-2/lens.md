# Zoom lens, 6 elements, 29.01 to 54.35 mm, f/3.9 to 7.3

- lens: US5585971A/example-2
- source: US5585971A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.01 to 54.35
- f_number: 3.9 to 7.3
- half_field_deg: 36.7 to 21.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized variable magnification lens". It
has 6 elements and 2 aspheric surfaces. The focal length is 29.01 to 54.35 mm at f/3.9 to 7.3, with
a half field of 36.7 to 21.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 29.01 | 3.9 | 36.7 | 8.89 | 8.499486 |
| 2 | 37.88 | not given | not given | 4.99 | 17.97757 |
| 3 | 54.35 | 7.3 | 21.7 | 1.13 | 35.54829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.577 | 1.8 | 1.58313 / 59.4 | element 1 |
| 2 | 30.93 | 1.2 | air | asphere |
| 3 | 45.831 | 1.3 | 1.65844 / 50.9 | element 2 |
| 4 | 14.709 | 1.82 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | 35.155 | 1 | 1.84666 / 23.8 | element 3 |
| 7 | 18.928 | 3.88 | 1.60311 / 60.7 | element 4 |
| 8 | -11.289 | d8 | air |  |
| 9 | -40.105 | 2.58 | 1.64769 / 33.8 | element 5 |
| 10 | -20.879 | 4.43 | air | asphere |
| 11 | -10.617 | 1.2 | 1.713 / 53.8 | element 6 |
| 12 | -156.476 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.82161E-04 | 3.32441E-06 | -8.47425E-08 | 3.25524E-09 |
| 10 | 0 | -4.4453E-05 | -1.01111E-07 | -2.26853E-09 | -3.98911E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.01 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 37.88 | mm | 0.152 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 54.35 | mm | 0.217 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
