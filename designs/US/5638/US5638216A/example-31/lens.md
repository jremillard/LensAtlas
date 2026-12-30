# Zoom lens, 10 elements, 1 to 7.79 mm, f/1.86 to 2.68

- lens: US5638216A/example-31
- source: US5638216A
- example: Example 31, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.79
- f_number: 1.86 to 2.68
- half_field_deg: 28 to 3.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 1 to 7.79 mm at f/1.86 to 2.68, with a half field of 28 to 3.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.86 | 28 | 0.16 | 2.24 | 0.68 | 0.39 | 0.249582 |
| 2 | 2.9 | not given | not given | 1.41 | 0.99 | 0.32 | 0.74 | 0.261663 |
| 3 | 7.79 | 2.68 | 3.9 | 2.14 | 0.26 | 0.68 | 0.38 | 0.269687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.7772 | 0.1739 | 1.84666 / 23.8 | element 1 |
| 2 | 3.1453 | 0.7609 | 1.60311 / 60.7 | element 2 |
| 3 | -36.7529 | 0.0326 | air |  |
| 4 | 2.7433 | 0.4891 | 1.7725 / 49.6 | element 3 |
| 5 | 8.3269 | d5 | air |  |
| 6 | 6.5847 | 0.1087 | 1.7725 / 49.6 | element 4 |
| 7 | 0.9898 | 0.3478 | air |  |
| 8 | -1.8354 | 0.1087 | 1.6968 / 55.5 | element 5 |
| 9 | 1.4686 | 0.2174 | air |  |
| 10 | 1.9545 | 0.2391 | 1.84666 / 23.8 | element 6 |
| 11 | 7.0798 | d11 | air |  |
| 12 | infinity | 0.24 | air | stop |
| 13 | 1.52137 | 0.6304 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -14.1577 | d14 | air |  |
| 15 | 1.987 | 0.1087 | 1.84666 / 23.8 | element 8 |
| 16 | 0.9927 | 0.0283 | air |  |
| 17 | 1.04193 | 0.7609 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -2.52232 | d18 | air | asphere |
| 19 | -2.8966 | 0.1304 | 1.834 / 37.2 | element 10 |
| 20 | -29.9496 | 0.5 | air |  |
| 21 | infinity | 0.8696 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.299301 | -2.52283E-02 | -8.96295E-03 | -3.54838E-03 | 3.15122E-03 |
| 17 | -0.281863 | -1.56598E-02 | 3.22462E-02 | 6.44363E-02 | -5.41075E-02 |
| 18 | -5.37213 | -3.7426E-02 | 2.30585E-02 | -2.67079E-03 | -1.44925E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 31 in text.md |
| f_2 | focal length | position 2 | 2.9 | mm | 0.051 | printed | lens table of Example 31 in text.md |
| f_3 | focal length | position 3 | 7.79 | mm | 0.0312 | printed | lens table of Example 31 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The Abbe number of element 6 is printed as 3.8. Used here is 23.8, as for the same glass in the
  other examples of the patent.
