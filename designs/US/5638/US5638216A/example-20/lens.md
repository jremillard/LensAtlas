# Zoom lens, 9 elements, 1 to 11.4 mm, f/1.8 to 2.1

- lens: US5638216A/example-20
- source: US5638216A
- example: Example 20, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.4
- f_number: 1.8 to 2.1
- half_field_deg: 32.6 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 11.4 mm at f/1.8 to 2.1, with a half field of 32.6 to 3.2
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 32.6 | 0.16 | 4.28 | 1.44 | 1.5 | 0.237474 |
| 2 | 3.43 | not given | not given | 2.68 | 1.76 | 0.68 | 2.26 | 0.234525 |
| 3 | 11.4 | 2.1 | 3.2 | 4.16 | 0.28 | 1.44 | 1.5 | 0.246409 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.3789 | 0.32 | 1.80518 / 25.4 | element 1 |
| 2 | 4.7799 | 1.42 | 1.60311 / 60.7 | element 2 |
| 3 | -1958.8153 | 0.04 | air |  |
| 4 | 4.4274 | 0.76 | 1.6935 / 53.2 | element 3 |
| 5 | 11.8724 | d5 | air |  |
| 6 | 5.2203 | 0.1 | 1.883 / 40.8 | element 4 |
| 7 | 1.3294 | 0.6969 | air |  |
| 8 | -2.2055 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 2.4676 | 0.22 | air |  |
| 10 | 3.1846 | 0.36 | 1.84666 / 23.8 | element 6 |
| 11 | -17.8021 | d11 | air |  |
| 12 | infinity | 0.22 | air | stop |
| 13 | 2.9619 | 0.54 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -9.3072 | d14 | air |  |
| 15 | 3.4498 | 0.1 | 1.84666 / 23.8 | element 8 |
| 16 | 1.4681 | 0.82 | 1.58313 / 59.4 | element 9 |
| 17 | -3.7291 | d17 | air | asphere |
| 18 | infinity | 1.06 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 1.1367 | -1.6291E-02 | -1.1777E-03 | -1.3402E-03 | 3.34E-04 |
| 17 | -2.9337 | 6.4953E-04 | -4.1835E-03 | 7.1471E-04 | -5.8849E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 20 in text.md |
| f_2 | focal length | position 2 | 3.43 | mm | 0.0137 | printed | lens table of Example 20 in text.md |
| f_3 | focal length | position 3 | 11.4 | mm | 0.051 | printed | lens table of Example 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
