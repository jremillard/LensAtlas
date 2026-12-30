# Zoom lens, 10 elements, 1.46 to 2.42 mm, f/1.98 to 2.04

- lens: US10120171B2/embodiment-2
- source: US10120171B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.46 to 2.42
- f_number: 1.98 to 2.04
- half_field_deg: 89.7 to 88.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 6 aspheric surfaces. The focal length is 1.46 to 2.42 mm at f/1.98
to 2.04, with a half field of 89.7 to 88.4 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 1.46 | 1.98 | 89.7 | 12.88 | 1.36 |
| 2 | 1.94 | 2.01 | not given | 5.62 | 2.14 |
| 3 | 2.42 | 2.04 | 88.4 | 1.25 | 2.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.67 | 2.03 | 1.7738 / 47.2 | element 1, asphere |
| 2 | 15.145 | 3.71 | air | asphere |
| 3 | 25.025 | 2.67 | 1.883 / 40.8 | element 2 |
| 4 | 6.598 | 6.13 | air |  |
| 5 | -13.823 | 7.11 | 1.9591 / 17.5 | element 3 |
| 6 | -12.862 | 1.06 | air |  |
| 7 | -10.254 | 2.54 | 1.6968 / 55.5 | element 4 |
| 8 | -34.468 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | -17.2 | 4.32 | 1.5533 / 71.7 | element 5, asphere |
| 11 | -12.356 | 0.51 | air | asphere |
| 12 | 12.349 | 4.32 | 1.804 / 46.6 | element 6 |
| 13 | -35.019 | 2.49 | air |  |
| 14 | 16.997 | 0.89 | 1.9229 / 18.9 | element 7 |
| 15 | 5.28 | 1.65 | 1.5952 / 67.7 | element 8 |
| 16 | 10.022 | 0.29 | air |  |
| 17 | 6.53 | 2.6 | 1.497 / 81.5 | element 9 |
| 18 | -16.076 | 0.18 | air |  |
| 19 | 27.266 | 1.13 | 1.5533 / 71.7 | element 10, asphere |
| 20 | 40.47 | d20 | air | asphere |
| 21 | infinity | 1.78 | 1.5163 / 64.1 |  |
| 22 | infinity | 0.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.42649E-05 | 5.5303E-09 | 4.42439E-14 | -3.92522E-25 |
| 2 | 0 | -1.40515E-05 | -2.71675E-08 | 2.65497E-20 | 0 |
| 10 | 0 | -3.17879E-04 | 8.90059E-06 | -5.18004E-08 | 0 |
| 11 | 0 | 6.66133E-05 | 4.69466E-06 | 5.78842E-08 | 0 |
| 19 | 0 | -9.64488E-05 | -4.52675E-08 | 2.79924E-21 | 0 |
| 20 | 0 | 7.2178E-04 | 5.46851E-05 | 1.52312E-07 | -1.05963E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.46 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.94 | mm | 0.00776 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 2.42 | mm | 0.00968 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
