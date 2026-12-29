# Zoom lens, 9 elements, 4.41 to 52.65 mm, f/3.67 to 7.19

- lens: US9170407B2/example-2
- source: US9170407B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.41 to 52.65
- f_number: 3.67 to 7.19
- half_field_deg: 41.4 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 9 elements and 5 aspheric surfaces. The focal length is 4.41 to 52.65 mm
at f/3.67 to 7.19, with a half field of 41.4 to 4.15 degrees. The table gives 3 positions.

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
| 1 | 4.41 | 3.67 | 41.4 | 0.33 | 15.4 | 3.55 | 2.6 |
| 2 | 26.2 | 5.5 | 8.32 | 13.24 | 2.61 | 5.32 | 7.77 |
| 3 | 52.65 | 7.19 | 4.15 | 16.41 | 0.55 | 15.7 | 3.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.024 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 13.567 | 3.57 | 1.61881 / 63.9 | element 2 |
| 3 | -324.889 | d3 | air | asphere |
| 4 | -72.744 | 0.5 | 1.88202 / 37.2 | element 3, asphere |
| 5 | 6.109 | 2.56 | air | asphere |
| 6 | -45.1 | 0.3 | 1.7725 / 49.6 | element 4 |
| 7 | 14.416 | 0.05 | air |  |
| 8 | 8.789 | 1.34 | 1.95906 / 17.5 | element 5 |
| 9 | 23.782 | d9 | air |  |
| 10 | infinity | -0.2 | air | stop |
| 11 | 5.08 | 1.39 | 1.62263 / 58.2 | element 6, asphere |
| 12 | -14.894 | 0.1 | air | asphere |
| 13 | 3.791 | 1.17 | 1.51633 / 64.1 | element 7 |
| 14 | 12.488 | 0.3 | 2.001 / 29.1 | element 8 |
| 15 | 3.118 | 1.34 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 10.576 | 1.64 | 1.60311 / 60.6 | element 9 |
| 18 | 58.426 | d18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 20 | infinity | 1.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 211.834 | 9.82232E-06 | -1.68796E-08 | 7.28713E-11 |
| 4 | -522.778 | 2.8815E-04 | -5.20263E-06 | 2.784E-08 |
| 5 | 0.241106 | 5.12556E-04 | 1.23025E-05 | 2.98141E-07 |
| 11 | -0.0883597 | -8.56019E-04 | -1.44733E-05 | 0 |
| 12 | -6.36725 | 5.12214E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.16 | mm | 0.0166 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 26.2 | mm | 0.105 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.33 | mm | 0.0373 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 52.65 | mm | 0.211 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.66 | mm | 0.0263 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `bf_3` (calculated 4.69373): printed BF is the table's own distance to the
  image (spaces plus filter t/n), not exactly the paraxial focus.
- Field: the plots of the patent are labelled up to these angles. The table prints 5.44, 8.41 and
  4.21, of which the first is evidently a misprint.
