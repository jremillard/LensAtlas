# Zoom lens, 8 elements, 7.9 to 22.8 mm, f/2.88 to 5.36

- lens: US7589906B2/example-5
- source: US7589906B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.9 to 22.8
- f_number: 2.88 to 5.36
- half_field_deg: 29.1 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and an image pickup
apparatus including the same". It has 8 elements and 3 aspheric surfaces. The focal length is 7.9 to
22.8 mm at f/2.88 to 5.36, with a half field of 29.1 to 10.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 7.9 | 2.88 | 29.1 | 16.28 | 5.85 | 0.91 | 1.269379 |
| 2 | 19.51 | not given | not given | 2.77 | 6 | 8.23 | 1.276401 |
| 3 | 22.8 | 5.36 | 10.9 | 1.45 | 6.03 | 10.31 | 1.254128 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.929 | 1.6 | 1.882997 / 40.8 | element 1 |
| 2 | 6.087 | 1.44 | air | asphere |
| 3 | 9.451 | 2 | 1.805181 / 25.4 | element 2 |
| 4 | 36.058 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 11.016 | 1.82 | 1.80238 / 40.6 | element 3, asphere |
| 7 | -27.412 | 1.51 | 1.84666 / 23.9 | element 4 |
| 8 | 14.369 | 0.71 | air |  |
| 9 | 8.875 | 2.35 | 1.48749 / 70.2 | element 5 |
| 10 | -8.925 | d10 | air |  |
| 11 | -6.384 | 2 | 1.68378 / 31.1 | element 6, asphere |
| 12 | -4.063 | 0.9 | 1.882997 / 40.8 | element 7 |
| 13 | -13.262 | d13 | air |  |
| 14 | 164.676 | 1 | 1.54427 / 70.6 | element 8 |
| 15 | -221.43 | 0.5 | air |  |
| 16 | infinity | 2.1 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.7941 | 1.2748E-03 | -2.16773E-05 | 4.67321E-07 | -4.93431E-09 |
| 6 | -2.02521 | -1.55242E-04 | -4.67749E-06 | -4.59994E-07 | 1.07536E-08 |
| 11 | 0 | -3.79452E-04 | -9.23099E-05 | 1.12599E-05 | -7.53575E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.9 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 19.51 | mm | 0.078 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 22.8 | mm | 0.0912 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
