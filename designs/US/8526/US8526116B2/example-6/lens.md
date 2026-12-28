# Zoom lens, 12 elements, 4.98 to 48.07 mm, f/3.89 to 6.87

- lens: US8526116B2/example-6
- source: US8526116B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.98 to 48.07
- f_number: 3.89 to 6.87
- half_field_deg: 40.02 to 4.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 12 elements and 9 aspheric surfaces. The focal length is
4.98 to 48.07 mm at f/3.89 to 6.87, with a half field of 40.02 to 4.67 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.98 | 3.89 | 40.025 | 0.5 | 13.87 | 5.7 | 8.8 | 1.15 |
| 2 | 14.53 | 5.94 | 14.92 | 6.98 | 7.39 | 1.87 | 10.57 | 3.22 |
| 3 | 48.07 | 6.87 | 4.675 | 13.59 | 0.78 | 0.93 | 3.67 | 11.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.617 | 0.6 | 1.91082 / 35.25 | element 1 |
| 2 | 26.397 | 1.3 | air |  |
| 3 | infinity | 12.5 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 40.941 | 2.54 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -16.57 | 0.2 | air | asphere |
| 7 | 12.788 | 2.21 | 1.497 / 81.61 | element 3 |
| 8 | -1110.979 | d8 | air |  |
| 9 | 23.733 | 0.45 | 1.8061 / 40.88 | element 4, asphere |
| 10 | 3.999 | 2.45 | air | asphere |
| 11 | -7.884 | 0.4 | 1.7725 / 49.6 | element 5 |
| 12 | -20.492 | 0.2 | air |  |
| 13 | 18.263 | 1.29 | 1.92286 / 20.88 | element 6 |
| 14 | -39.1 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.798 | 2.81 | 1.58313 / 59.38 | element 7, asphere |
| 17 | -8284.202 | 0.3 | air | asphere |
| 18 | 22.145 | 1.37 | 1.50212 / 53.46 | element 8 |
| 19 | -2002.086 | 0.97 | air |  |
| 20 | -1699.213 | 0.4 | 1.91082 / 35.25 | element 9 |
| 21 | 5.264 | 2.49 | 1.4971 / 81.56 | element 10 |
| 22 | -9.833 | d22 | air | asphere |
| 23 | -10.248 | 0.4 | 1.883 / 40.76 | element 11 |
| 24 | 57.41 | d24 | air |  |
| 25 | 30 | 2.25 | 1.53071 / 55.69 | element 12, asphere |
| 26 | -8.954 | 0.6 | air | asphere |
| 27 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.4 | air |  |
| 29 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -6.25108E-05 | -1.72547E-08 | -2.08623E-09 | 0 |
| 6 | 0 | -5.55562E-06 | -8.80122E-08 | -2.30137E-09 | 0 |
| 9 | 0 | -5.72637E-04 | 5.5424E-06 | -1.99201E-07 | 0 |
| 10 | 0 | -1.53138E-03 | -6.16398E-05 | -7.50957E-08 | -4.5737E-07 |
| 16 | 0 | -3.90171E-04 | -1.32077E-05 | -7.49447E-07 | -2.55835E-08 |
| 17 | 0 | -1.5997E-04 | -1.50117E-05 | -1.89E-06 | 3.77025E-08 |
| 22 | 0 | 5.09649E-04 | 1.71231E-06 | 3.66261E-06 | -1.636E-07 |
| 25 | 0 | -5.51937E-04 | 7.16367E-07 | 2.56257E-06 | -1.20484E-07 |
| 26 | 0 | 6.27287E-04 | -5.56227E-05 | 4.99951E-06 | -1.54861E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.98 | mm | 0.0199 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 14.53 | mm | 0.0581 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 48.07 | mm | 0.192 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
