# Zoom lens, 11 elements, 1.67 to 8.32 mm, f/1.6 to 3.5

- lens: US9715092B2/embodiment-8
- source: US9715092B2
- example: Embodiment 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.67 to 8.32
- f_number: 1.6 to 3.5
- half_field_deg: 95.11 to 27.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 1.67 to 8.32 mm
at f/1.6 to 3.5, with a half field of 95.11 to 27.71 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1.67 | 1.6 | 95.11 | 0.5 | 25.26 | 1.5 | 1.66 |
| 2 | 2.76 | 1.86 | 94.95 | 0.56 | 13.04 | 3.63 | 2.76 |
| 3 | 8.32 | 3.5 | 27.71 | 0.62 | 1.5 | 7.59 | 15.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.936 | 1.1 | 1.788 / 47.4 | element 1 |
| 2 | 11.68 | 4.46 | air |  |
| 3 | 34.847 | 0.75 | 1.788 / 47.4 | element 2 |
| 4 | 7.299 | 8.22 | air |  |
| 5 | -21.543 | 0.45 | 1.755 / 52.3 | element 3 |
| 6 | 28.56 | d6 | air |  |
| 7 | 27.485 | 0.45 | 1.497 / 81.5 | element 4 |
| 8 | 14.534 | 1.6 | 1.95906 / 17.5 | element 5 |
| 9 | 49.301 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 12.493 | 6 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -40.391 | 2.3 | air | asphere |
| 13 | 39.19 | 0.4 | 1.84666 / 23.8 | element 7 |
| 14 | 9.077 | 2.96 | 1.497 / 81.5 | element 8 |
| 15 | -14.975 | 0.15 | air |  |
| 16 | 440.811 | 1.05 | 1.497 / 81.5 | element 9 |
| 17 | -32.689 | d17 | air |  |
| 18 | -29.587 | 0.7 | 1.7725 / 49.6 | element 10 |
| 19 | -305.083 | d19 | air |  |
| 20 | 14.495 | 2.09 | 1.497 / 81.5 | element 11 |
| 21 | -38.318 | 2 | air |  |
| 22 | infinity | 2 | 1.51633 / 64.1 |  |
| 23 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.235887 | -7.55418E-05 | -3.32982E-07 | 8.59163E-09 | -1.45109E-10 |
| 12 | 0 | 1.12583E-04 | -6.22943E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.67 | mm | 0.00668 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.82 | mm | 0.0193 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 2.76 | mm | 0.011 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.82 | mm | 0.0193 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 8.32 | mm | 0.0333 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.82 | mm | 0.0193 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 27.71 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Image height 2.4 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 4 mm at position 2: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
