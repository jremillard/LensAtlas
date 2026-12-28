# Zoom lens, 9 elements, 4.62 to 64 mm, f/3.62 to 7.19

- lens: US9170407B2/example-3
- source: US9170407B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.62 to 64
- f_number: 3.62 to 7.19
- half_field_deg: 34.22 to 3.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 9 elements and 5 aspheric surfaces. The focal length is 4.62 to 64 mm at
f/3.62 to 7.19, with a half field of 34.22 to 3.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.62 | 3.62 | 34.22 | 0.3 | 15.5 | 3.22 | 3.41 |
| 2 | 35.34 | 5.58 | 6.26 | 14.17 | 2.25 | 7.28 | 8.24 |
| 3 | 64 | 7.19 | 3.47 | 16.21 | 0.55 | 17.41 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.217 | 0.65 | 1.90366 / 31.3 | element 1 |
| 2 | 11.388 | 4.61 | 1.55332 / 71.7 | element 2 |
| 3 | -117.884 | d3 | air | asphere |
| 4 | -27.555 | 0.5 | 1.88202 / 37.2 | element 3, asphere |
| 5 | 6.229 | 2.28 | air | asphere |
| 6 | 367.642 | 0.3 | 1.7725 / 49.6 | element 4 |
| 7 | 13.07 | 0.05 | air |  |
| 8 | 8.142 | 1.19 | 2.10205 / 16.8 | element 5 |
| 9 | 15.215 | d9 | air |  |
| 10 | infinity | -0.2 | air | stop |
| 11 | 4.758 | 1.45 | 1.59201 / 67 | element 6, asphere |
| 12 | -13.876 | 0.1 | air | asphere |
| 13 | 4.006 | 1.15 | 1.58144 / 40.8 | element 7 |
| 14 | 29.994 | 0.3 | 2.001 / 29.1 | element 8 |
| 15 | 3.165 | 1.34 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 11.483 | 1.69 | 1.60311 / 60.6 | element 9 |
| 18 | 206.466 | d18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 20 | infinity | 1.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 26.5834 | 1.71375E-05 | -4.5169E-08 | 1.39286E-10 |
| 4 | -124.84 | 1.97084E-04 | -3.3791E-06 | 1.45681E-08 |
| 5 | -0.457096 | 1.19908E-03 | 6.67977E-07 | 9.73749E-07 |
| 11 | -1.06976 | 1.39183E-04 | 2.87949E-06 | 0 |
| 12 | -4.40633 | 3.44933E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.62 | mm | 0.0185 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.97 | mm | 0.0199 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 35.34 | mm | 0.141 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.56 | mm | 0.032 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 4.99482), `bf_3` (calculated 4.5967): printed BF is the
  table's own distance to the image (spaces plus filter t/n), not exactly the paraxial focus.
