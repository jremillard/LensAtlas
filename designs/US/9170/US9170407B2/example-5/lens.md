# Zoom lens, 9 elements, 4.62 to 68 mm, f/3.59 to 7.19

- lens: US9170407B2/example-5
- source: US9170407B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.62 to 68
- f_number: 3.59 to 7.19
- half_field_deg: 34.22 to 3.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 9 elements and 5 aspheric surfaces. The focal length is 4.62 to 68 mm at
f/3.59 to 7.19, with a half field of 34.22 to 3.26 degrees. The table gives 3 positions.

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
| 1 | 4.62 | 3.59 | 34.22 | 0.29 | 15.7 | 3.52 | 3.35 |
| 2 | 36.43 | 5.54 | 6.07 | 14.39 | 2.41 | 7.44 | 8.5 |
| 3 | 68 | 7.19 | 3.26 | 16.47 | 0.55 | 17.99 | 2.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.359 | 0.65 | 2.001 / 29.1 | element 1 |
| 2 | 11.937 | 4.4 | 1.55332 / 71.7 | element 2 |
| 3 | -97.205 | d3 | air | asphere |
| 4 | -25.618 | 0.5 | 1.88202 / 37.2 | element 3, asphere |
| 5 | 6.529 | 2.24 | air | asphere |
| 6 | 203.305 | 0.3 | 1.7725 / 49.6 | element 4 |
| 7 | 11.956 | 0.05 | air |  |
| 8 | 7.802 | 1.21 | 2.10205 / 16.8 | element 5 |
| 9 | 13.953 | d9 | air |  |
| 10 | infinity | -0.2 | air | stop |
| 11 | 4.81 | 1.44 | 1.59201 / 67 | element 6, asphere |
| 12 | -14.05 | 0.1 | air | asphere |
| 13 | 3.952 | 1.18 | 1.58144 / 40.8 | element 7 |
| 14 | 32.181 | 0.3 | 2.001 / 29.1 | element 8 |
| 15 | 3.155 | 1.34 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 11.437 | 1.68 | 1.60311 / 60.6 | element 9 |
| 18 | 186.295 | d18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 20 | infinity | 1.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 11.1058 | 1.82234E-05 | -4.44618E-08 | 1.50183E-10 |
| 4 | -116.941 | 1.80125E-04 | -1.1455E-06 | -2.24229E-08 |
| 5 | -0.355304 | 1.27172E-03 | -6.65481E-06 | 1.53874E-06 |
| 11 | -1.07727 | 1.49726E-04 | 4.26719E-06 | 0 |
| 12 | -1.56394 | 1.48142E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.62 | mm | 0.0185 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.89 | mm | 0.0196 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 36.43 | mm | 0.146 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.04 | mm | 0.0402 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.53 | mm | 0.034 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 4.86214), `bf_2` (calculated 9.97889), `bf_3` (calculated
  4.46892): printed BF is the table's own distance to the image (spaces plus filter t/n), not
  exactly the paraxial focus.
