# Zoom lens, 10 elements, 1 to 12.09 mm, f/1.85 to 2.17

- lens: US6049431A/example-1
- source: US6049431A
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.09
- f_number: 1.85 to 2.17
- half_field_deg: 36.6 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 12.09 mm at f/1.85 to 2.17, with a half field of 36.6 to 3.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 36.6 | 0.34 | 5.47 | 1.64 | 0.777624 |
| 2 | 5.42 | not given | not given | 4.36 | 1.45 | 0.39 | 2.03256 |
| 3 | 12.09 | 2.17 | 3.5 | 5.49 | 0.31 | 1.07 | 1.367563 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.714 | 0.64 | 1.84666 / 23.8 | element 1 |
| 2 | 8.471 | 1.2 | air |  |
| 3 | 9.116 | 2 | 1.51633 / 64.2 | element 2 |
| 4 | -98.727 | 0.06 | air |  |
| 5 | 11.897 | 1.03 | 1.603112 / 60.7 | element 3 |
| 6 | 110.967 | 0.06 | air |  |
| 7 | 6.887 | 0.91 | 1.772499 / 49.6 | element 4 |
| 8 | 16.247 | d8 | air |  |
| 9 | 21.688 | 0.18 | 1.882997 / 40.8 | element 5 |
| 10 | 1.847 | 0.85 | air |  |
| 11 | -2.83 | 0.18 | 1.696797 / 55.5 | element 6 |
| 12 | 3.062 | 0.27 | air |  |
| 13 | 3.822 | 0.48 | 1.84666 / 23.8 | element 7 |
| 14 | -30.395 | d14 | air |  |
| 15 | infinity | 0.33 | air | stop |
| 16 | 3.223 | 0.67 | 1.583126 / 59.4 | element 8, asphere |
| 17 | -11.919 | d17 | air |  |
| 18 | 3.737 | 0.21 | 1.84666 / 23.8 | element 9 |
| 19 | 1.583 | 0.04 | air |  |
| 20 | 1.722 | 0.94 | 1.583126 / 59.4 | element 10 |
| 21 | -4.363 | 1.21 | air | asphere |
| 22 | infinity | 1.17 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -1.886 | -1.887E-04 | -1.544E-04 | -1.929E-04 | 3.988E-05 |
| 21 | -4.76 | -1.017E-02 | -2.201E-03 | -2.286E-03 | 4.801E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 5.42 | mm | 0.0217 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.09 | mm | 0.0484 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
