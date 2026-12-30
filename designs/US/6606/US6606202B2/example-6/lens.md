# Zoom lens, 11 elements, 3.79 to 36.36 mm, f/1.85 to 2.62

- lens: US6606202B2/example-6
- source: US6606202B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.79 to 36.36
- f_number: 1.85 to 2.62
- half_field_deg: 30.7 to 3.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 11 elements and 3 aspheric surfaces. The focal length is 3.79 to 36.36 mm at
f/1.85 to 2.62, with a half field of 30.7 to 3.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.79 | 1.85 | 30.7 | 0.6 | 10.45 | 4.04 | 2.92 | 1.767603 |
| 2 | 8.98 | not given | not given | 5.56 | 5.5 | 1.78 | 5.18 | 1.764729 |
| 3 | 36.36 | 2.62 | 3.55 | 10.51 | 0.54 | 4.48 | 2.48 | 1.75983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.696 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 13.476 | 5.2 | 1.51633 / 64.1 | element 2 |
| 3 | -56.453 | 0.17 | air |  |
| 4 | 13.46 | 2.64 | 1.83481 / 42.7 | element 3 |
| 5 | 70.639 | d5 | air |  |
| 6 | 67.959 | 0.5 | 1.883 / 40.8 | element 4 |
| 7 | 3.914 | 2 | air |  |
| 8 | -6.347 | 0.5 | 1.58313 / 59.4 | element 5, asphere |
| 9 | 5.624 | 1.78 | 1.84666 / 23.9 | element 6 |
| 10 | 357.817 | d10 | air |  |
| 11 | 9.009 | 1.71 | 1.8061 / 40.7 | element 7, asphere |
| 12 | -197.481 | 0.9 | air |  |
| 13 | infinity | 1.9 | air | stop |
| 14 | 17.019 | 0.5 | 1.84666 / 23.9 | element 8 |
| 15 | 5.639 | 1.88 | 1.48749 / 70.2 | element 9 |
| 16 | 93.344 | d16 | air |  |
| 17 | 10.496 | 2.38 | 1.6691 / 55.4 | element 10, asphere |
| 18 | -7.875 | 0.5 | 1.84666 / 23.9 | element 11 |
| 19 | -17.19 | d19 | air |  |
| 20 | infinity | 3.6 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.75426 | -2.4665E-04 | -5.5503E-06 | -2.8815E-06 | -1.2889E-07 |
| 11 | -1.4204 | 2.1544E-05 | 4.4267E-06 | -6.0715E-07 | 2.4579E-08 |
| 17 | -3.8862 | 1.416E-04 | 3.9443E-06 | -9.5635E-07 | 4.8923E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.79 | mm | 0.0152 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 8.98 | mm | 0.0359 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 36.36 | mm | 0.145 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
