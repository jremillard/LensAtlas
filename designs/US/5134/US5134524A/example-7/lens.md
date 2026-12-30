# Zoom lens, 11 elements, 1 to 5.59 mm, f/1.8 to 2.4

- lens: US5134524A/example-7
- source: US5134524A
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.59
- f_number: 1.8 to 2.4
- half_field_deg: 24.55 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 11
elements and one aspheric surface. The focal length is 1 to 5.59 mm at f/1.8 to 2.4, with a half
field of 24.55 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 24.55 | 0.15 | 1.31 | 0.69 | 0.917691 |
| 2 | 2.5 | not given | not given | 1.89 | 0.58 | 0.51 | 1.098894 |
| 3 | 5.59 | 2.4 | 4.7 | 2.92 | 0.15 | 0.98 | 0.626527 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.693 | 0.139 | 1.80518 / 25.4 | element 1 |
| 2 | 3.8 | 0.526 | 1.51633 / 64.1 | element 2 |
| 3 | -10.454 | 0.021 | air |  |
| 4 | 2.953 | 0.354 | 1.65844 / 50.9 | element 3 |
| 5 | 9.04 | d5 | air |  |
| 6 | 6.662 | 0.086 | 1.7495 / 35.3 | element 4 |
| 7 | 0.769 | 0.257 | air |  |
| 8 | -0.944 | 0.086 | 1.51835 / 60.3 | element 5 |
| 9 | 1.295 | 0.247 | 1.84666 / 23.9 | element 6 |
| 10 | -5.789 | d10 | air |  |
| 11 | infinity | 0.15 | air | stop |
| 12 | 3.885 | 0.333 | 1.6968 / 55.5 | element 7 |
| 13 | -1.794 | 0.063 | air |  |
| 14 | -1.412 | 0.086 | 1.80518 / 25.4 | element 8 |
| 15 | -3.43 | 0.016 | air |  |
| 16 | 1.882 | 0.215 | 1.51633 / 64.1 | element 9 |
| 17 | 3.741 | d17 | air |  |
| 18 | 2.644 | 0.086 | 1.80518 / 25.4 | element 10 |
| 19 | 1.355 | 0.024 | air |  |
| 20 | 1.482 | 0.462 | 1.60311 / 60.7 | element 11 |
| 21 | -1.97 | 0.537 | air | asphere |
| 22 | infinity | 0.645 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 21 | 0 | 7.194E-02 | -3.08E-02 | 1.937E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 2.5 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 5.59 | mm | 0.0224 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
