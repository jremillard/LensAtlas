# Zoom lens, 2 elements, 31 to 48.5 mm, f/5.9 to 9.23

- lens: US6011648A/table-5
- source: US6011648A
- example: Table 5, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31 to 48.5
- f_number: 5.9 to 9.23
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system having an optical element made of
resin". It has 2 elements and 4 aspheric surfaces. The focal length is 31 to 48.5 mm at f/5.9 to
9.23. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d1 | d4 | d6 |
|---|---|---|---|---|---|---|
| 1 | 31 | 5.9 | not given | 2 | 14.324 | 12.128248 |
| 2 | 36.7 | 6.99 | not given | 4.5 | 8.572 | 24.601548 |
| 3 | 48.5 | 9.23 | not given | 8 | 1 | 50.289616 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | infinity | 0.736 | air | stop |
| 3 | -14.496 | 5.381 | 1.51728 / 69.43 | element 1, asphere |
| 4 | -7.345 | d4 | air | asphere |
| 5 | -21.277 | 6.133 | 1.62017 / 24.01 | element 2, asphere |
| 6 | -75.383 | d6 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 9.097 | -3.2782E-04 | -3.6928E-06 | -1.6457E-07 | 7.8284E-10 | -1.9359E-11 | 0 | 0 |
| 4 | 0.0704 | -4.5534E-05 | -2.6518E-06 | 2.7099E-08 | 1.0353E-10 | -2.2597E-11 | 0 | 0 |
| 5 | 1.894 | 8.975E-05 | -1.7712E-07 | -4.2223E-08 | 9.1605E-10 | -1.8828E-13 | -3.1908E-14 | -2.8518E-16 |
| 6 | 5.4258 | 2.2461E-05 | 8.4453E-07 | -3.939E-08 | 5.9651E-10 | -3.1746E-12 | 2.5005E-15 | 2.1781E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31 | mm | 0.124 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 36.7 | mm | 0.147 | printed | lens table of Table 5 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent shows two diaphragms, S1 at surface 1 and S2 at surface 2, and does not say which one
  sets the F-number. S2 is taken: with it the oblique beams at positions 2 and 3 are about 15 times
  sharper than with S1.
