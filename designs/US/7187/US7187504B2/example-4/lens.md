# Zoom lens, 13 elements, 1 to 19.75 mm, f/1.65 to 3.69

- lens: US7187504B2/example-4
- source: US7187504B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.75
- f_number: 1.65 to 3.69
- half_field_deg: 28.75 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pick up apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 1 to 19.75 mm
at f/1.65 to 3.69, with a half field of 28.75 to 1.6 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.65 | 28.75 | 0.14 | 7.43 | 0.45 | 1.9 | 0.398908 |
| 2 | 14.13 | not given | not given | 5.13 | 0.23 | 1.81 | 2.74 | 0.391839 |
| 3 | 19.75 | 3.69 | 1.6 | 6.08 | 0.19 | 0.22 | 3.43 | 0.396507 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.769 | 0.29 | 1.84666 / 23.9 | element 1 |
| 2 | 6.493 | 0.12 | air |  |
| 3 | 6.993 | 1.02 | 1.43387 / 95.1 | element 2 |
| 4 | -32.095 | 0.05 | air |  |
| 5 | 5.526 | 0.85 | 1.496999 / 81.5 | element 3 |
| 6 | 18.437 | d6 | air |  |
| 7 | 10.618 | 0.15 | 1.772499 / 49.6 | element 4 |
| 8 | 1.998 | 0.68 | air | asphere |
| 9 | -2.941 | 0.15 | 1.603112 / 60.6 | element 5 |
| 10 | 2.815 | 0.21 | air |  |
| 11 | 3.281 | 0.44 | 1.92286 / 18.9 | element 6 |
| 12 | 8.599 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 4.865 | 0.7 | 1.696797 / 55.5 | element 7, asphere |
| 15 | -8.557 | 0.05 | air |  |
| 16 | 12.257 | 0.17 | 1.846659 / 23.8 | element 8 |
| 17 | 2.317 | 1.07 | 1.696797 / 55.5 | element 9 |
| 18 | -3.875 | d18 | air |  |
| 19 | -4.74 | 0.15 | 1.603112 / 60.6 | element 10 |
| 20 | 1.451 | 0.49 | 1.84666 / 23.9 | element 11 |
| 21 | 2.504 | d21 | air |  |
| 22 | 2.389 | 0.15 | 1.84666 / 23.9 | element 12 |
| 23 | 1.2 | 1.16 | 1.583126 / 59.4 | element 13 |
| 24 | -2.468 | 0.24 | air | asphere |
| 25 | infinity | 0.9 | 1.51633 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -0.00223929 | -6.76013E-04 | 3.50842E-04 | 1.15932E-04 | 1.5321E-04 | 1.56987E-04 |
| 14 | 2.72962 | -1.13848E-02 | -1.00212E-03 | 2.60387E-04 | 1.57109E-04 | -9.63308E-05 |
| 24 | -2.19862 | -1.46808E-02 | 5.84113E-02 | -1.38768E-02 | -7.47825E-02 | 4.8141E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14.13 | mm | 0.0565 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 19.75 | mm | 0.079 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
