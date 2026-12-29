# Zoom lens, 8 elements, 5.5 to 16.5 mm, f/2.55 to 4.95

- lens: US6888683B2/example-1
- source: US6888683B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 16.5
- f_number: 2.55 to 4.95
- half_field_deg: 35.35 to 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera". It has 8 elements and
2 aspheric surfaces. The focal length is 5.5 to 16.5 mm at f/2.55 to 4.95, with a half field of
35.35 to 13.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.55 | 35.35 | 14.24 | 5.02 | 1 | 1.487221 |
| 2 | 10.83 | not given | not given | 4.39 | 4.59 | 9.56 | 1.482915 |
| 3 | 16.5 | 4.95 | 13.3 | 1.01 | 1.34 | 18.23 | 1.49118 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.124 | 0.8 | 1.7433 / 49.3 | element 1, asphere |
| 2 | 8.081 | 1.7 | air |  |
| 3 | 41.202 | 0.8 | 1.804 / 46.6 | element 2 |
| 4 | 7.977 | 2 | air |  |
| 5 | 11.377 | 2 | 1.846659 / 23.8 | element 3 |
| 6 | 34.56 | d6 | air |  |
| 7 | 8.026 | 2.08 | 1.772499 / 49.6 | element 4 |
| 8 | 36.765 | 1.21 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 10.357 | 1.83 | 1.7433 / 49.2 | element 5, asphere |
| 11 | -7.057 | 0.7 | 1.698947 / 30.1 | element 6 |
| 12 | 5.746 | d12 | air |  |
| 13 | 17.773 | 1.52 | 1.696797 / 55.5 | element 7 |
| 14 | 305.433 | d14 | air |  |
| 15 | 10.446 | 2.3 | 1.563839 / 60.7 | element 8 |
| 16 | 49.455 | 2 | air |  |
| 17 | infinity | 2.61 | 1.51633 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.65845E-04 | -3.59273E-07 | 1.45015E-08 | -1.03399E-10 |
| 10 | 0 | -4.51789E-04 | -1.37143E-05 | 1.65165E-06 | -1.7958E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.83 | mm | 0.0433 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
