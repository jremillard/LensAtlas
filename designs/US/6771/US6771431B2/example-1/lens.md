# Zoom lens, 9 elements, 1 to 2.87 mm, f/2.87 to 4.8

- lens: US6771431B2/example-1
- source: US6771431B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.87
- f_number: 2.87 to 4.8
- half_field_deg: 31.35 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera equipped with zoom
lens". It has 9 elements and one aspheric surface. The focal length is 1 to 2.87 mm at f/2.87 to
4.8, with a half field of 31.35 to 11.95 degrees. The table gives 3 positions.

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
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.87 | 31.35 | 3.54 | 0.74 | 0.5 | 0.187692 |
| 2 | 2.12 | not given | not given | 0.93 | 1.84 | 0.61 | 0.180153 |
| 3 | 2.87 | 4.8 | 11.95 | 0.31 | 2.64 | 0.69 | 0.178051 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.517 | 0.41 | 1.712995 / 53.9 | element 1 |
| 2 | -48.127 | 0.07 | air |  |
| 3 | 7.281 | 0.15 | 1.834 / 37.2 | element 2 |
| 4 | 1.733 | 0.47 | air |  |
| 5 | 44.462 | 0.15 | 1.531717 / 48.8 | element 3 |
| 6 | 1.527 | 0.38 | air |  |
| 7 | 1.959 | 0.33 | 1.84666 / 23.9 | element 4 |
| 8 | 3.985 | d8 | air |  |
| 9 | 4.079 | 0.29 | 1.7433 / 49.3 | element 5 |
| 10 | -4.16 | 0.09 | air | asphere |
| 11 | infinity | 0.09 | air | stop |
| 12 | 0.937 | 0.4 | 1.712995 / 53.9 | element 6 |
| 13 | -2.335 | 0.1 | 1.6727 / 32.1 | element 7 |
| 14 | 0.654 | d14 | air |  |
| 15 | 3.035 | 0.36 | 1.517417 / 52.4 | element 8 |
| 16 | -1.479 | 0.09 | 1.84666 / 23.9 | element 9 |
| 17 | -2.372 | d17 | air |  |
| 18 | infinity | 0.36 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.843033 | 1.94116E-02 | -3.81432E-03 | 1.00799E-01 | -1.81189E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.12 | mm | 0.00848 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 2.87 | mm | 0.0115 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
