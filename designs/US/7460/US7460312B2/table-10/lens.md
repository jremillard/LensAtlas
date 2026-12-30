# Zoom lens, 7 elements, 8.1 to 23.15 mm, f/2.9 to 5.5

- lens: US7460312B2/table-10
- source: US7460312B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 23.15
- f_number: 2.9 to 5.5
- half_field_deg: 31.9 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 7 elements and 5 aspheric
surfaces. The focal length is 8.1 to 23.15 mm at f/2.9 to 5.5, with a half field of 31.9 to 11.8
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
| 1 | 8.1 | 2.9 | 31.9 | 15.28 | 4.99 | 3.13 | 0.591368 |
| 2 | 13.7 | 3.8 | 19.4 | 6.94 | 10.93 | 2.3 | 0.590928 |
| 3 | 23.15 | 5.5 | 11.8 | 1.8 | 19.5 | 1.3 | 0.584736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1290.007 | 0.7 | 1.883 / 40.8 | element 1 |
| 2 | 8.454 | 2 | air |  |
| 3 | 19.527 | 1.85 | 1.83291 / 24.1 | element 2, asphere |
| 4 | -1000 | d4 | air | asphere |
| 5 | infinity | 0.6 | air | stop in the patent, stop |
| 6 | 6.416 | 1.85 | 1.58636 / 60.9 | 5 in the patent, element 3, asphere |
| 7 | -24.239 | 0.1 | air | 6 in the patent, asphere |
| 8 | 8.522 | 1.6 | 1.7725 / 49.6 | 7 in the patent, element 4 |
| 9 | -16.422 | 1.5 | 1.8061 / 33.3 | 8 in the patent, element 5 |
| 10 | 3.905 | d10 | air | 9 in the patent |
| 11 | 47.492 | 2.4 | 1.688 / 55.8 | 10 in the patent, element 6, asphere |
| 12 | -12.987 | 0.9 | 1.6727 / 32.1 | 11 in the patent, element 7 |
| 13 | -19.802 | d13 | air | 12 in the patent |
| 14 | infinity | 0.9 | 1.51633 / 64.1 | 13 in the patent |
| 15 | infinity | 0.51 | air | 14 in the patent |
| 16 | infinity | 0.5 | 1.51633 / 64.1 | 15 in the patent |
| 17 | infinity | d17 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.6203E-05 | -8.2348E-07 | 3.7448E-08 | -4.5172E-11 |
| 4 | 0 | -1.8821E-04 | -5.371E-07 | -7.5388E-10 | 5.5213E-11 |
| 6 | 0 | -4.5726E-04 | 3.248E-06 | -9.7755E-07 | 0 |
| 7 | 0 | 1.0819E-04 | 4.5225E-06 | -7.8139E-07 | 0 |
| 11 | 0 | -5.0747E-05 | 3.0417E-06 | -5.3035E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 13.7 | mm | 0.0548 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.00685 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 23.15 | mm | 0.0926 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0116 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
