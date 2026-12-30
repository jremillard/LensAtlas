# Zoom lens, 11 elements, 3.37 to 133.14 mm, f/1.65 to 5.13

- lens: US7755845B2/example-3
- source: US7755845B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.37 to 133.14
- f_number: 1.65 to 5.13
- half_field_deg: 33.72 to 0.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 3.37 to 133.14 mm at f/1.65
to 5.13, with a half field of 33.72 to 0.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.37 | 1.65 | 33.72 | 0.53 | 26.78 | 12.18 | 10.95 | 1.171833 |
| 2 | 30.37 | 2 | 4.24 | 20.83 | 6.48 | 8.28 | 14.84 | 1.177038 |
| 3 | 133.14 | 5.13 | 0.97 | 25.9 | 1.4 | 21.62 | 1.5 | 1.22266 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.145 | 1.7 | 1.84666 / 23.4 | element 1 |
| 2 | 37.812 | 5.2 | 1.51633 / 64.1 | element 2 |
| 3 | -1579.582 | 0.2 | air |  |
| 4 | 39.279 | 3.76 | 1.51633 / 64.1 | element 3 |
| 5 | 488.34 | 0.2 | air |  |
| 6 | 26.082 | 2.87 | 1.6968 / 55.5 | element 4 |
| 7 | 55.834 | d7 | air |  |
| 8 | 47.213 | 0.7 | 2.0006 / 25.5 | element 5 |
| 9 | 6.2 | 3.49 | air |  |
| 10 | -20.205 | 0.6 | 1.6935 / 53.2 | element 6 |
| 11 | 7.195 | 2.96 | 1.92286 / 18.9 | element 7 |
| 12 | 63.59 | d12 | air |  |
| 13 | infinity | 0.61 | air | stop |
| 14 | 44.069 | 2.7 | 1.58313 / 59.4 | element 8, asphere |
| 15 | 2684.252 | d15 | air | asphere |
| 16 | 15.178 | 2.7 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -57.162 | 0.35 | air | asphere |
| 18 | 151.323 | 0.6 | 1.84666 / 23.8 | element 10 |
| 19 | 13.724 | 3.31 | 1.60311 / 60.6 | element 11 |
| 20 | -17.477 | d20 | air |  |
| 21 | infinity | 0.3 | 1.514 / 70 |  |
| 22 | infinity | 1.51 | air |  |
| 23 | infinity | 0.8 | 1.544 / 60 |  |
| 24 | infinity | 0.6 | air |  |
| 25 | infinity | 0.7 | 1.49 / 70 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -3.259 | -2.098E-04 | 0 | 0 | 0 |
| 15 | 263000 | -1.921E-04 | 8.548E-07 | 0 | 0 |
| 16 | -2.213 | -1.787E-05 | 2.311E-07 | -7.668E-09 | 7.3E-11 |
| 17 | 34.54 | 6.617E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.37 | mm | 0.0135 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.43 | mm | 0.0617 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 30.37 | mm | 0.121 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.33 | mm | 0.0773 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 133.14 | mm | 0.533 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.95 | mm | 0.0666 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** `bf_3` is printed as 5.95 and calculates to 6.02. The focal length is more
  than 130 mm there, so the rounding of the table and a slight refocus move the image by this much.
  The two other positions agree.
