# Zoom lens, 11 elements, 1 to 5.55 mm, f/1.8 to 2.4

- lens: US5134524A/example-12
- source: US5134524A
- example: Example 12, in text.md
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 24.55 | 0.14 | 1.28 | 0.85 | 0.857393 |
| 2 | 2.46 | not given | not given | 1.87 | 0.55 | 0.67 | 1.041885 |
| 3 | 5.55 | 2.4 | 4.7 | 2.89 | 0.13 | 1.13 | 0.581325 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.107 | 0.139 | 1.80518 / 25.4 | element 1 |
| 2 | 3.716 | 0.537 | 1.51633 / 64.1 | element 2 |
| 3 | -9.672 | 0.021 | air |  |
| 4 | 2.896 | 0.354 | 1.65844 / 50.9 | element 3 |
| 5 | 8.874 | d5 | air |  |
| 6 | 7.391 | 0.086 | 1.834 / 37.2 | element 4 |
| 7 | 0.783 | 0.241 | air |  |
| 8 | -0.936 | 0.086 | 1.51823 / 59 | element 5 |
| 9 | 1.295 | 0.247 | 1.84666 / 23.9 | element 6 |
| 10 | -4.058 | d10 | air |  |
| 11 | infinity | 0.16 | air | stop |
| 12 | 1.588 | 0.483 | 1.58313 / 59.4 | element 7 |
| 13 | -1.542 | 0.055 | air | asphere |
| 14 | -1.373 | 0.086 | 1.80518 / 25.4 | element 8 |
| 15 | -3.883 | d15 | air |  |
| 16 | 3.986 | 0.086 | 1.84666 / 23.9 | element 9 |
| 17 | 1.829 | 0.078 | air |  |
| 18 | 6.766 | 0.258 | 1.60311 / 60.7 | element 10 |
| 19 | -2.113 | 0.016 | air |  |
| 20 | 1.784 | 0.268 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | 0.537 | air |  |
| 22 | infinity | 0.645 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 3.512E-02 | 3.204E-02 | -7.259E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 2.46 | mm | 0.00984 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 5.55 | mm | 0.0222 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
