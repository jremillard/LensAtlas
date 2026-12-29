# Zoom lens, 3 elements, 36.2 to 67.73 mm, f/5.79 to 10.87

- lens: US5218478A/example-5
- source: US5218478A
- example: Example 5, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.73
- f_number: 5.79 to 10.87
- half_field_deg: 30.86 to 17.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized zoom lens". It has 3 elements and
one aspheric surface. The focal length is 36.2 to 67.73 mm at f/5.79 to 10.87, with a half field of
30.86 to 17.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 |
|---|---|---|---|---|---|
| 1 | 36.2 | 5.79 | 30.865 | 24.83 | 5.993048 |
| 2 | 51.4 | not given | not given | 17.92 | 21.135626 |
| 3 | 67.73 | 10.87 | 17.715 | 13.95 | 37.412528 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.9 | 1.5 | 1.58306 / 30.2 | element 1, asphere |
| 2 | 14.61 | 8.45 | air |  |
| 3 | 200.48 | 3 | 1.497 / 81.6 | element 2 |
| 4 | -12.61 | 1 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -17.77 | 1.7 | 1.60311 / 60.7 | element 3 |
| 7 | 1252.95 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -9.01E-05 | -9.3E-07 | 2.12E-09 | -7.43E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 51.4 | mm | 0.206 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 67.73 | mm | 0.271 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The heading prints F = 39.19 for the short end, the table of spaces 36.20. The spaces give 36.20,
  and the printed angle belongs to it.
