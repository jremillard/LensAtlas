# Zoom lens, 9 elements, 6.63 to 44.36 mm, f/3.45 to 4.74

- lens: US7433132B2/example-10
- source: US7433132B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.63 to 44.36
- f_number: 3.45 to 4.74
- half_field_deg: 33.95 to 4.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.63 to
44.36 mm at f/3.45 to 4.74, with a half field of 33.95 to 4.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.63 | 3.45 | 33.955 | 0.27 | 12.65 | 5.69 | 5.17 |
| 2 | 16.65 | 4.69 | 13.35 | 5.4 | 7.15 | 12.69 | 5.1 |
| 3 | 44.36 | 4.74 | 4.895 | 11.68 | 1.74 | 13.85 | 2.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.981 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 13.053 | 3.75 | 1.59201 / 67.07 | element 2 |
| 3 | -66.14 | d3 | air | asphere |
| 4 | -100.665 | 0.9 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 7.729 | 2.13 | air | asphere |
| 6 | -16.155 | 0.7 | 1.883 / 40.76 | element 4 |
| 7 | 11.324 | 0.2 | air |  |
| 8 | 10.621 | 1.87 | 1.94595 / 17.98 | element 5 |
| 9 | 2576.77 | d9 | air |  |
| 10 | infinity | 0 | air | stop |
| 11 | 5.669 | 2.88 | 1.497 / 81.54 | element 6, asphere |
| 12 | -14.592 | 0.1 | air | asphere |
| 13 | 6.99 | 1.57 | 1.762 / 40.1 | element 7 |
| 14 | -856.715 | 0.41 | 1.74 / 28.3 | element 8 |
| 15 | 3.868 | d15 | air |  |
| 16 | 22.699 | 1.8 | 1.7432 / 49.34 | element 9, asphere |
| 17 | -62.571 | d17 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.00437E-05 | -3.0152E-08 | -5.50854E-10 | 3.81914E-12 |
| 4 | 0 | -1.2283E-05 | 3.19778E-06 | 1.49784E-08 | -1.44514E-09 |
| 5 | -0.836 | 1.95528E-04 | 1.69233E-05 | 1.70976E-08 | 1.78784E-08 |
| 11 | -3.831 | 1.95133E-03 | -6.49873E-05 | 2.66321E-06 | -9.19166E-08 |
| 12 | 0 | 4.30798E-04 | 1.52421E-07 | 1.09883E-06 | -9.2134E-08 |
| 16 | 0 | 5.94648E-05 | 1.25383E-05 | -6.35142E-07 | 1.34623E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.63 | mm | 0.0265 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 16.65 | mm | 0.0666 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 44.36 | mm | 0.177 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
