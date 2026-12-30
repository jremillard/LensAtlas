# Zoom lens, 7 elements, 1 to 5.55 mm, f/1.8 to 2.4

- lens: US5134524A/example-21
- source: US5134524A
- example: Example 21, in text.md
- type: zoom lens
- elements: 7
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

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 7 elements
and 5 aspheric surfaces. The focal length is 1 to 5.55 mm at f/1.8 to 2.4, with a half field of
24.55 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 24.55 | 0.21 | 1.81 | 1.31 | 1.000962 |
| 2 | 2.56 | not given | not given | 1.95 | 0.75 | 1.01 | 1.297429 |
| 3 | 5.55 | 2.4 | 4.7 | 2.97 | 0.13 | 1.35 | 0.960457 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.472 | 0.139 | 1.78472 / 25.7 | element 1 |
| 2 | 3.187 | 0.107 | air |  |
| 3 | 2.382 | 0.731 | 1.60311 / 60.7 | element 2, asphere |
| 4 | -7.852 | d4 | air | asphere |
| 5 | -2.548 | 0.086 | 1.7432 / 49.3 | element 3 |
| 6 | 0.726 | 0.313 | air | asphere |
| 7 | 1.69 | 0.247 | 1.80518 / 25.4 | element 4 |
| 8 | 5.147 | d8 | air |  |
| 9 | infinity | 0.13 | air | stop |
| 10 | 2.207 | 0.301 | 1.60311 / 60.7 | element 5, asphere |
| 11 | -9.711 | d11 | air |  |
| 12 | 2.283 | 0.086 | 1.84666 / 23.9 | element 6 |
| 13 | 1.121 | 0.016 | air |  |
| 14 | 1.175 | 0.462 | 1.60311 / 60.7 | element 7 |
| 15 | -2.394 | 0.537 | air | asphere |
| 16 | infinity | 0.645 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.998E-03 | -6.729E-04 | -3.751E-04 |
| 4 | 0 | 4.39E-03 | -6.121E-04 | -1.113E-04 |
| 6 | 0 | -4.179E-01 | 1.636E-01 | -2.229E+00 |
| 10 | 0 | -3.262E-02 | -2.253E-03 | -4.352E-03 |
| 15 | 0 | 2.254E-02 | -1.402E-02 | -2.66E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 21 in text.md |
| f_2 | focal length | position 2 | 2.56 | mm | 0.0102 | printed | lens table of Example 21 in text.md |
| f_3 | focal length | position 3 | 5.55 | mm | 0.0222 | printed | lens table of Example 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
