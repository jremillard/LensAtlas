# Zoom lens, 13 elements, 1 to 19.5 mm, f/1.65 to 3.69

- lens: US7187504B2/example-1
- source: US7187504B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.5
- f_number: 1.65 to 3.69
- half_field_deg: 28.75 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pick up apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 1 to 19.5 mm at
f/1.65 to 3.69, with a half field of 28.75 to 1.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.75 | 0.14 | 6.31 | 0.89 | 2.01 | 0.309464 |
| 2 | 9.31 | not given | not given | 5.5 | 0.91 | 2.28 | 0.65 | 0.300688 |
| 3 | 19.5 | 3.69 | 1.6 | 6.52 | 0.24 | 0.28 | 2.31 | 0.301304 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.966 | 0.29 | 1.84666 / 23.9 | element 1 |
| 2 | 6.564 | 0.12 | air |  |
| 3 | 7.63 | 0.82 | 1.43387 / 95.1 | element 2 |
| 4 | -46.775 | 0.05 | air |  |
| 5 | 5.371 | 0.88 | 1.603112 / 60.6 | element 3 |
| 6 | 23.654 | d6 | air |  |
| 7 | 28.447 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.488 | 0.52 | air |  |
| 9 | -2.068 | 0.15 | 1.804 / 46.6 | element 5 |
| 10 | 8.091 | 0.21 | air |  |
| 11 | 6.512 | 0.44 | 1.84666 / 23.9 | element 6 |
| 12 | -4.557 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 5.317 | 0.77 | 1.696797 / 55.5 | element 7, asphere |
| 15 | -6.321 | 0.05 | air |  |
| 16 | 22.247 | 0.17 | 1.846659 / 23.8 | element 8 |
| 17 | 2.59 | 1.07 | 1.696797 / 55.5 | element 9 |
| 18 | -4.573 | d18 | air |  |
| 19 | -4.188 | 0.15 | 1.603112 / 60.6 | element 10 |
| 20 | 1.42 | 0.49 | 1.84666 / 23.9 | element 11 |
| 21 | 2.789 | d21 | air |  |
| 22 | 2.47 | 0.15 | 1.84666 / 23.9 | element 12 |
| 23 | 1.173 | 1.2 | 1.583126 / 59.4 | element 13 |
| 24 | -2.036 | 0.24 | air | asphere |
| 25 | infinity | 0.9 | 1.51633 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 1.48517 | -7.64901E-03 | -1.46274E-03 | 5.13877E-04 | 1.05015E-04 | -6.03397E-05 |
| 24 | -5.32458 | -5.70017E-02 | 9.57074E-02 | -1.73295E-02 | -1.41032E-01 | 1.00773E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 9.31 | mm | 0.0372 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 19.5 | mm | 0.078 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
