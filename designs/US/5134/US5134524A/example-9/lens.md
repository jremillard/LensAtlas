# Zoom lens, 11 elements, 1 to 5.55 mm, f/1.8 to 2.4

- lens: US5134524A/example-9
- source: US5134524A
- example: Example 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.55
- f_number: 1.8 to 2.4
- half_field_deg: 24.55 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 11
elements and one aspheric surface. The focal length is 1 to 5.55 mm at f/1.8 to 2.4, with a half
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
| 1 | 1 | 1.8 | 24.55 | 0.16 | 1.27 | 0.63 | 0.887156 |
| 2 | 2.51 | not given | not given | 1.9 | 0.54 | 0.45 | 1.068004 |
| 3 | 5.55 | 2.4 | 4.7 | 2.92 | 0.11 | 0.91 | 0.607643 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.015 | 0.139 | 1.78472 / 25.7 | element 1 |
| 2 | 3.705 | 0.526 | 1.51633 / 64.1 | element 2 |
| 3 | -11.122 | 0.021 | air |  |
| 4 | 2.976 | 0.354 | 1.65844 / 50.9 | element 3 |
| 5 | 9.879 | d5 | air |  |
| 6 | 5.965 | 0.086 | 1.7495 / 35.3 | element 4 |
| 7 | 0.764 | 0.256 | air |  |
| 8 | -0.933 | 0.086 | 1.51835 / 60.3 | element 5 |
| 9 | 1.295 | 0.247 | 1.84666 / 23.9 | element 6 |
| 10 | -5.777 | d10 | air |  |
| 11 | infinity | 0.14 | air | stop |
| 12 | 3.234 | 0.333 | 1.6968 / 55.5 | element 7 |
| 13 | -1.828 | 0.066 | air |  |
| 14 | -1.392 | 0.086 | 1.80518 / 25.4 | element 8 |
| 15 | -3.313 | 0.016 | air |  |
| 16 | 1.964 | 0.215 | 1.51633 / 64.1 | element 9 |
| 17 | 3.373 | d17 | air |  |
| 18 | 2.595 | 0.086 | 1.80518 / 25.4 | element 10 |
| 19 | 1.296 | 0.024 | air |  |
| 20 | 1.428 | 0.462 | 1.60311 / 60.7 | element 11 |
| 21 | -1.857 | 0.537 | air | asphere |
| 22 | infinity | 0.645 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 21 | 0 | 7.159E-02 | -2.944E-02 | 5.983E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 2.51 | mm | 0.01 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 5.55 | mm | 0.0222 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
