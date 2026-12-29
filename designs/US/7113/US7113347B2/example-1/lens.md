# Zoom lens, 8 elements, 1 to 1.99 mm, f/2.9 to 4.12

- lens: US7113347B2/example-1
- source: US7113347B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.99
- f_number: 2.9 to 4.12
- half_field_deg: 34.3 to 18.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 8 elements and 3 aspheric surfaces. The focal length is 1 to 1.99 mm at f/2.9 to 4.12,
with a half field of 34.3 to 18.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.9 | 34.3 | 1.88 | 0.77 | 0.6 | 0.231329 |
| 2 | 1.5 | not given | not given | 0.8 | 1.43 | 0.58 | 0.225215 |
| 3 | 1.99 | 4.12 | 18.4 | 0.41 | 2.34 | 0.32 | 0.218472 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.468 | 0.21 | 1.6747 / 54.9 | element 1 |
| 2 | 0.993 | 0.21 | air | asphere |
| 3 | 2.407 | 0.1 | 1.72825 / 28.5 | element 2 |
| 4 | 1.188 | 0.19 | air |  |
| 5 | 1.486 | 0.32 | 1.84666 / 23.8 | element 3 |
| 6 | 5.074 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 0.981 | 0.38 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -4.331 | 0.04 | air |  |
| 10 | -1.864 | 0.14 | 1.51633 / 64.1 | element 5 |
| 11 | 0.906 | 0.13 | air |  |
| 12 | 17.071 | 0.08 | 1.84666 / 23.8 | element 6 |
| 13 | 0.966 | 0.35 | 1.772499 / 49.6 | element 7 |
| 14 | -1.646 | d14 | air |  |
| 15 | 2.41 | 0.25 | 1.58313 / 59.5 | element 8, asphere |
| 16 | -38.921 | d16 | air |  |
| 17 | infinity | 0.43 | 1.54427 / 70.6 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.23832E-01 | -2.29538E-02 | -2.45611E-01 | 3.31822E-01 | -2.96505E-01 |
| 8 | 0 | -5.7978E-02 | -1.08652E-02 | 2.34725E-02 | 2.63031E-01 | 0 |
| 15 | 0 | 5.91674E-04 | -5.06821E-02 | 2.87149E-01 | -5.94448E-01 | 4.55368E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 1.99 | mm | 0.00796 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
