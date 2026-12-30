# Zoom lens, 8 elements, 6.45 to 30.88 mm, f/3.28 to 5.74

- lens: US7319562B2/example-1
- source: US7319562B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 30.88
- f_number: 3.28 to 5.74
- half_field_deg: 27.45 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the zoom lens system". It has 8 elements and 4 aspheric surfaces. The focal length is 6.45
to 30.88 mm at f/3.28 to 5.74, with a half field of 27.45 to 6.2 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.28 | 27.45 | 1.3 | 14.73 | 5.7 | 1.44 | 1.319617 |
| 2 | 19.61 | not given | not given | 11.09 | 3.95 | 10.28 | 2.56 | 1.316614 |
| 3 | 30.88 | 5.74 | 6.2 | 13.82 | 1.45 | 15.19 | 1.44 | 1.310942 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.262 | 0.8 | 1.84666 / 23.9 | element 1 |
| 2 | 14.82 | 3.2 | 1.696797 / 55.5 | element 2 |
| 3 | 145.686 | d3 | air |  |
| 4 | -57.748 | 1.2 | 1.86153 / 40.4 | element 3, asphere |
| 5 | 5.324 | 1.94 | air | asphere |
| 6 | 9.241 | 1.7 | 1.92286 / 18.9 | element 4 |
| 7 | 20.001 | d7 | air |  |
| 8 | 6.895 | 2.1 | 1.51633 / 64.1 | element 5, asphere |
| 9 | -13.974 | 0.3 | air |  |
| 10 | 6.242 | 1.5 | 1.772499 / 49.6 | element 6 |
| 11 | 13.75 | 1.1 | 1.84666 / 23.9 | element 7 |
| 12 | 3.791 | d12 | air |  |
| 13 | 10.057 | 1.9 | 1.583126 / 59.4 | element 8, asphere |
| 14 | 101.381 | d14 | air |  |
| 15 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 6.34186E-05 | 0 | 0 | 0 |
| 5 | -3.49961 | 2.37E-03 | -6.03356E-05 | 1.58479E-06 | -1.64088E-08 |
| 8 | -2.26447 | 1.79021E-04 | 4.68002E-06 | -1.03392E-06 | 0 |
| 13 | 0 | 1.17574E-05 | 1.75485E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 19.61 | mm | 0.0784 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 30.88 | mm | 0.124 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
