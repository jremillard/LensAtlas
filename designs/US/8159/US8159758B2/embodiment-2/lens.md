# Zoom lens, 9 elements, 5.12 to 44.13 mm, f/2.87 to 6.08

- lens: US8159758B2/embodiment-2
- source: US8159758B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 44.13
- f_number: 2.87 to 6.08
- half_field_deg: 34.2 to 5.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having same". It has 9 elements and 4 aspheric surfaces. The focal length is 5.12 to 44.13 mm at
f/2.87 to 6.08, with a half field of 34.2 to 5.02 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 2.87 | 34.2 | 0.4 | 17.22 | 5.84 | 2.5 |
| 2 | 19.28 | 4.37 | 11.4 | 12.68 | 1.85 | 3.8 | 11.31 |
| 3 | 44.13 | 6.08 | 5.02 | 26.54 | 1 | 20.64 | 3.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.307 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 19.15 | 2.5 | 1.59282 / 68.6 | element 2 |
| 3 | 88.514 | d3 | air |  |
| 4 | 72.335 | 0.7 | 1.883 / 40.8 | element 3 |
| 5 | 7.175 | 3.06 | air |  |
| 6 | -23.549 | 0.55 | 1.76753 / 49.3 | element 4 |
| 7 | 27.562 | 0.23 | air | asphere |
| 8 | 12.089 | 1.4 | 2.00178 / 19.3 | element 5, asphere |
| 9 | 39.53 | d9 | air |  |
| 10 | infinity | -0.35 | air | stop |
| 11 | 7.83 | 2.1 | 1.59201 / 67 | element 6, asphere |
| 12 | -16.38 | 0.2 | air | asphere |
| 13 | 4.377 | 1.4 | 1.6968 / 55.5 | element 7 |
| 14 | 8.162 | 0.5 | 2.00069 / 25.5 | element 8 |
| 15 | 3.441 | d15 | air |  |
| 16 | 14.841 | 1.6 | 1.6968 / 55.5 | element 9 |
| 17 | 85.847 | d17 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -15.7174 | 5.10466E-05 | 4.65505E-06 | -1.71903E-07 | 0 |
| 8 | -0.0831755 | -9.6092E-05 | 1.24049E-06 | -5.51153E-08 | -6.2135E-10 |
| 11 | -1.2961 | -8.95252E-05 | -5.51173E-06 | 0 | 0 |
| 12 | -14.6404 | -3.52317E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.94 | mm | 0.0158 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 19.28 | mm | 0.0771 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.75 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 44.13 | mm | 0.177 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.34 | mm | 0.0221 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 5.36231): printed BF 5.34 is d17 + plate/n + last space; the
  paraxial focus of the rounded table is at 5.362.
