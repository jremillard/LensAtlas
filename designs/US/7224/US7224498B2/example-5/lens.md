# Zoom lens, 8 elements, 40.865 to 45.272 mm, f/2.76 to 2.87

- lens: US7224498B2/example-5
- source: US7224498B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40.865 to 45.272
- f_number: 2.76 to 2.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image reading apparatus". It has 8 elements
and 3 aspheric surfaces. The focal length is 40.865 to 45.272 mm at f/2.76 to 2.87. The table gives
2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 40.865 | 2.76 | not given | 15.464 | 7.212 | 11.417372 |
| 2 | 45.272 | 2.87 | not given | 2.995 | 6.493 | 13.34746 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.605 | 2.5 | 1.7495 / 35.3 | element 1 |
| 2 | 33.212 | 6.47 | air |  |
| 3 | 35.003 | 2.58 | 1.76182 / 26.5 | element 2 |
| 4 | 59.804 | d4 | air |  |
| 5 | 28.208 | 5.89 | 1.6968 / 55.5 | element 3, asphere |
| 6 | -197.406 | 0.2 | air |  |
| 7 | 22.569 | 5.37 | 1.60311 / 60.6 | element 4 |
| 8 | 35.091 | 1.12 | air |  |
| 9 | -117.824 | 6.47 | 1.78472 / 25.7 | element 5 |
| 10 | 21.814 | 1.53 | air |  |
| 11 | infinity | 2.69 | air | stop |
| 12 | 20.782 | 2.65 | 1.48749 / 70.2 | element 6 |
| 13 | -110.116 | d13 | air |  |
| 14 | -56.57 | 2.29 | 1.58306 / 30.2 | element 7 |
| 15 | -20.425 | 2.27 | air | asphere |
| 16 | -12.595 | 4.7 | 1.49171 / 57.4 | element 8 |
| 17 | -44.903 | 0 | air | asphere |
| 18 | infinity | 0.7 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.400013 | 9.5079E-07 | 1.68737E-09 | 4.47396E-12 |
| 15 | 0.876396 | 3.13488E-05 | -1.51977E-07 | -2.91064E-09 |
| 17 | 26.2273 | 2.37193E-05 | -3.86405E-07 | 8.19581E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.865 | mm | 0.163 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 45.272 | mm | 0.181 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
