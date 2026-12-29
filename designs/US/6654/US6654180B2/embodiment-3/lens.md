# Zoom lens, 5 elements, 6.06 to 11.21 mm, f/3.3 to 4.1

- lens: US6654180B2/embodiment-3
- source: US6654180B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.06 to 11.21
- f_number: 3.3 to 4.1
- half_field_deg: 28.55 to 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 5
elements and 3 aspheric surfaces. The focal length is 6.06 to 11.21 mm at f/3.3 to 4.1, with a half
field of 28.55 to 16.4 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.06 | 3.3 | 28.55 | 9.524 | 7.827 | 0.0006869112 |
| 2 | 8.24 | not given | not given | 5.254 | 9.499 | 0.0004702765 |
| 3 | 11.21 | 4.1 | 16.4 | 2.112 | 11.775 | 0.0001809489 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.65 | 0.85 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 4.1836 | 1.71705 | air |  |
| 3 | 5.5146 | 1.6 | 1.84667 / 23.8 | element 2 |
| 4 | 7.8945 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 4.2463 | 1.5 | 1.69078 / 53 | element 3, asphere |
| 7 | -32.8833 | 0.14437 | air | asphere |
| 8 | 8.8085 | 0.66366 | 1.84667 / 23.8 | element 4 |
| 9 | 3.5 | 2.176 | air |  |
| 10 | 20.3472 | 1.4 | 1.48749 / 70.2 | element 5 |
| 11 | -11.4698 | d11 | air |  |
| 12 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.68083 | 3.62433E-04 | 4.36244E-07 | 3.61685E-07 | -6.56129E-09 |
| 6 | -0.9105054 | 4.11495E-04 | -1.87979E-05 | -3.49109E-06 | -2.32073E-08 |
| 7 | 0.40135 | 8.93866E-04 | -1.47881E-04 | 8.70091E-06 | 3.59366E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06 | mm | 0.0242 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8.24 | mm | 0.033 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 11.21 | mm | 0.0448 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
