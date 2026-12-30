# Zoom lens, 10 elements, 1 to 7.88 mm, f/1.85 to 2.83

- lens: US5638216A/example-30
- source: US5638216A
- example: Example 30, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.88
- f_number: 1.85 to 2.83
- half_field_deg: 29.2 to 4.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 1 to 7.88 mm at f/1.85 to 2.83, with a half field of 29.2 to 4.05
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
| 1 | 1 | 1.85 | 29.2 | 0.13 | 2.36 | 0.69 | 0.37 | 0.396544 |
| 2 | 2.95 | not given | not given | 1.46 | 1.03 | 0.34 | 0.71 | 0.403577 |
| 3 | 7.88 | 2.83 | 4.05 | 2.25 | 0.24 | 0.69 | 0.37 | 0.390454 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.8938 | 0.1571 | 1.84666 / 23.8 | element 1 |
| 2 | 3.361 | 0.6632 | 1.60311 / 60.7 | element 2 |
| 3 | -19.4128 | 0.0349 | air |  |
| 4 | 2.6594 | 0.4188 | 1.7725 / 49.6 | element 3 |
| 5 | 7.0372 | d5 | air |  |
| 6 | 7.6805 | 0.0873 | 1.7725 / 49.6 | element 4 |
| 7 | 0.9721 | 0.3619 | air |  |
| 8 | -2.0784 | 0.0873 | 1.6968 / 55.5 | element 5 |
| 9 | 1.508 | 0.2063 | air |  |
| 10 | 1.9801 | 0.2967 | 1.84666 / 23.8 | element 6 |
| 11 | 9.8576 | d11 | air |  |
| 12 | infinity | 0.19 | air | stop |
| 13 | 1.55395 | 0.5759 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -103.1418 | d14 | air |  |
| 15 | 1.9131 | 0.1047 | 1.84666 / 23.8 | element 8 |
| 16 | 1.0111 | 0.0279 | air |  |
| 17 | 1.07126 | 0.7417 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -2.46575 | d18 | air | asphere |
| 19 | -3.6422 | 0.1047 | 1.834 / 37.2 | element 10 |
| 20 | 30.0019 | 0.5236 | air |  |
| 21 | infinity | 0.925 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.247719 | -2.29792E-02 | -1.04836E-02 | -2.04795E-03 | 3.12741E-03 |
| 17 | -0.260827 | -1.85863E-03 | 3.22762E-02 | 6.34142E-02 | -7.95425E-03 |
| 18 | -5.69574 | -2.01185E-02 | 8.17666E-03 | 5.61454E-02 | -1.2143E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 30 in text.md |
| f_2 | focal length | position 2 | 2.95 | mm | 0.0118 | printed | lens table of Example 30 in text.md |
| f_3 | focal length | position 3 | 7.88 | mm | 0.0315 | printed | lens table of Example 30 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
