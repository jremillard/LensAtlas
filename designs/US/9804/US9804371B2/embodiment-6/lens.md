# Zoom lens, 8 elements, 9.32 to 26.74 mm, f/2.06 to 5

- lens: US9804371B2/embodiment-6
- source: US9804371B2
- example: Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.32 to 26.74
- f_number: 2.06 to 5
- half_field_deg: 35.24 to 16.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 5 aspheric surfaces. The focal length is 9.32 to 26.74 mm
at f/2.06 to 5, with a half field of 35.24 to 16.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 9.32 | 2.06 | 35.24 | 16.81 | 0 | 6.09 | 5.32 |
| 2 | 12.6 | 2.5 | 32.09 | 11.62 | 0 | 10.67 | 4.77 |
| 3 | 26.74 | 5 | 16.46 | 1.9 | 1.33 | 27.51 | 4.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -149.616 | 1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 9.923 | 2.6 | air | asphere |
| 3 | 14.247 | 1.96 | 1.92286 / 18.9 | element 2 |
| 4 | 25.977 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 10.564 | 2.44 | 1.85135 / 40.1 | element 3, asphere |
| 8 | 130.563 | 0.2 | air | asphere |
| 9 | 12.238 | 2.61 | 1.883 / 40.8 | element 4 |
| 10 | -25.332 | 0.45 | 1.85478 / 24.8 | element 5 |
| 11 | 6.467 | 1.6 | air |  |
| 12 | -123.98 | 0.45 | 1.71736 / 29.5 | element 6 |
| 13 | 91.056 | 1.16 | 1.883 / 40.8 | element 7 |
| 14 | -32.744 | 0.38 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 62.493 | 3.2 | 1.59201 / 67 | element 8 |
| 17 | -23.9 | d17 | air | asphere |
| 18 | infinity | 1.09 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.15918E-05 | 1.27248E-06 | -2.08357E-08 | 1.54523E-10 | -3.96399E-13 |
| 2 | -0.239536 | -6.20719E-05 | 7.46478E-07 | 4.93964E-09 | -5.28344E-10 | 5.04254E-12 |
| 7 | 0.0345193 | -7.64178E-05 | -3.51226E-08 | 8.98315E-09 | 0 | 0 |
| 8 | 0 | 2.64384E-05 | 1.00689E-06 | 0 | 0 | 0 |
| 17 | 0 | 5.02392E-05 | -4.41539E-07 | 2.78134E-09 | -5.90323E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.32 | mm | 0.0373 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.68 | mm | 0.0307 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 12.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.13 | mm | 0.0285 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 26.74 | mm | 0.107 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.42 | mm | 0.0257 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
