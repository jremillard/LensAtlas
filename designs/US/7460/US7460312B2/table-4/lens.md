# Zoom lens, 7 elements, 8.12 to 23.02 mm, f/2.9 to 5.4

- lens: US7460312B2/table-4
- source: US7460312B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.12 to 23.02
- f_number: 2.9 to 5.4
- half_field_deg: 31.9 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 7 elements and 5 aspheric
surfaces. The focal length is 8.12 to 23.02 mm at f/2.9 to 5.4, with a half field of 31.9 to 11.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 8.12 | 2.9 | 31.9 | 15.06 | 5.72 | 2.92 | 0.578402 |
| 2 | 13.7 | 3.8 | 19.3 | 6.85 | 11.69 | 2.24 | 0.584991 |
| 3 | 23.02 | 5.4 | 11.7 | 1.92 | 20.48 | 1.3 | 0.564133 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1175.1 | 0.7 | 1.883 / 40.8 | element 1 |
| 2 | 8.271 | 2 | air |  |
| 3 | 19.124 | 1.85 | 1.83291 / 24.1 | element 2, asphere |
| 4 | -1033.468 | d4 | air | asphere |
| 5 | infinity | 0.6 | air | stop in the patent, stop |
| 6 | 6.667 | 1.85 | 1.69007 / 53 | 5 in the patent, element 3, asphere |
| 7 | -27.968 | 0.1 | air | 6 in the patent, asphere |
| 8 | 10.459 | 1.81 | 1.7725 / 49.6 | 7 in the patent, element 4 |
| 9 | -8.196 | 1.13 | 1.8061 / 33.3 | 8 in the patent, element 5 |
| 10 | 4.135 | d10 | air | 9 in the patent |
| 11 | 35.035 | 2.4 | 1.688 / 55.8 | 10 in the patent, element 6, asphere |
| 12 | -13.762 | 0.9 | 1.6727 / 32.1 | 11 in the patent, element 7 |
| 13 | -21.525 | d13 | air | 12 in the patent |
| 14 | infinity | 0.9 | 1.51633 / 64.1 | 13 in the patent |
| 15 | infinity | 0.51 | air | 14 in the patent |
| 16 | infinity | 0.5 | 1.51633 / 64.1 | 15 in the patent |
| 17 | infinity | d17 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.245E-05 | -1.0367E-07 | 6.403E-08 | 7.0446E-10 |
| 4 | 0 | -1.8928E-04 | -9.7631E-08 | 4.2668E-08 | 3.1779E-10 |
| 6 | 0 | -4.0392E-04 | 7.0682E-06 | -8.2483E-07 | 0 |
| 7 | 0 | 9.3358E-05 | 9.8647E-06 | -7.8819E-07 | 0 |
| 11 | 0 | -9.6521E-05 | 3.2744E-06 | -5.2019E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.12 | mm | 0.0325 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 13.7 | mm | 0.0548 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.00685 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 23.02 | mm | 0.0921 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0115 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
- **Doubtful value** `bf_1` (calculated 0.578402): printed fB is a constant 0.59; the paraxial focus
  of the printed data is 0.578.
- **Doubtful value** `bf_3` (calculated 0.564133): printed fB is a constant 0.59; the paraxial focus
  of the printed data is 0.564.
