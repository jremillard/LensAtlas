# Zoom lens, 10 elements, 1 to 10.01 mm, f/1.85 to 2.5

- lens: US5933283A/example-1
- source: US5933283A
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10.01
- f_number: 1.85 to 2.5
- half_field_deg: 30.85 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 10.01 mm at f/1.85 to 2.5, with a half field of 30.85 to 3.4
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.17 | 2.48 | 1.35 | 0.717485 |
| 2 | 3.37 | not given | not given | 1.63 | 1.02 | 0.51 | 1.568183 |
| 3 | 10.01 | 2.5 | 3.4 | 2.53 | 0.12 | 1.36 | 0.739648 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.168 | 0.17 | 1.846659 / 23.8 | element 1 |
| 2 | 3.618 | 1.2 | 1.696797 / 55.5 | element 2 |
| 3 | -23.963 | 0.04 | air |  |
| 4 | 3.274 | 0.64 | 1.772499 / 49.6 | element 3 |
| 5 | 9.385 | d5 | air |  |
| 6 | 9.119 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.886 | 0.47 | air |  |
| 8 | -1.285 | 0.12 | 1.603112 / 60.7 | element 5 |
| 9 | 1.367 | 0.47 | 1.846659 / 23.8 | element 6 |
| 10 | -20.061 | d10 | air |  |
| 11 | 1.317 | 0.66 | 1.6691 / 55.4 | element 7, asphere |
| 12 | -9.175 | 0.17 | air |  |
| 13 | infinity | 0.2 | air | stop |
| 14 | 1.673 | 0.12 | 1.922862 / 20.9 | element 8 |
| 15 | 0.975 | d15 | air |  |
| 16 | 1.587 | 0.61 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -1.913 | 0.12 | 1.846659 / 23.8 | element 10 |
| 18 | -4.587 | 0.18 | air |  |
| 19 | infinity | 0.85 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -1.12681 | 3.06172E-03 | -9.26342E-04 |
| 16 | -1.25939 | 1.82396E-02 | 1.68665E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 3.37 | mm | 0.0135 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 10.01 | mm | 0.04 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
