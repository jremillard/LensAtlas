# Zoom lens, 10 elements, 5.12 to 49.12 mm, f/3.31 to 6

- lens: US7885013B2/example-6
- source: US7885013B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.12 to 49.12
- f_number: 3.31 to 6
- half_field_deg: 40.01 to 4.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 10 elements and 7 aspheric surfaces. The focal length is 5.12 to 49.12 mm at
f/3.31 to 6, with a half field of 40.01 to 4.49 degrees. The table gives 5 positions.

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
| 1 | 5.12 | 3.31 | 40.01 | 0.2 | 16.21 | 3.53 | 3.69 |
| 2 | 8.82 | 4.22 | 23.51 | 3.69 | 12 | 8.15 | 3.3 |
| 3 | 15.93 | 5.07 | 13.39 | 8.52 | 8.32 | 12.37 | 3.49 |
| 4 | 28.29 | 5.81 | 7.72 | 13.2 | 5.37 | 15.72 | 3.34 |
| 5 | 49.12 | 6 | 4.485 | 17.05 | 1.25 | 16.45 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.198 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 17.942 | 3.62 | 1.7725 / 49.6 | element 2 |
| 3 | -154.362 | d3 | air | asphere |
| 4 | -144.967 | 0.6 | 1.816 / 46.62 | element 3 |
| 5 | 5.98 | 0.3 | 1.63494 / 23.22 | element 4 |
| 6 | 7.011 | 2.75 | air | asphere |
| 7 | -89.617 | 1.36 | 2.10225 / 16.79 | element 5 |
| 8 | -20.683 | 0.7 | 1.83481 / 42.71 | element 6 |
| 9 | 148.535 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 5.462 | 2.38 | 1.6935 / 53.21 | element 7, asphere |
| 12 | -20.953 | 0.1 | air | asphere |
| 13 | 5.602 | 1.46 | 1.497 / 81.54 | element 8 |
| 14 | 39.362 | 0.7 | 2.0033 / 28.27 | element 9 |
| 15 | 3.555 | d15 | air |  |
| 16 | 22.339 | 2.63 | 1.76802 / 49.24 | element 10, asphere |
| 17 | -18.692 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.47947E-06 | -1.14895E-10 | -7.3427E-11 | 2.62802E-13 |
| 6 | 0.487 | 6.04053E-05 | 7.39262E-06 | -3.44043E-07 | 2.04347E-09 |
| 9 | -2.956 | -3.3864E-04 | -8.97078E-07 | 6.18615E-08 | -5.19623E-09 |
| 11 | 0.983 | -1.18677E-03 | -3.05018E-05 | -3.05952E-06 | 5.76584E-08 |
| 12 | -9.993 | 4.92954E-04 | 2.24028E-05 | -3.36465E-06 | 5.75191E-07 |
| 16 | 0 | 6.91126E-05 | -1.44097E-06 | 0 | 0 |
| 17 | 0 | 9.8041E-05 | -3.86622E-06 | 4.27893E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.01 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 8.82 | mm | 0.0353 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.76 | mm | 0.019 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.51 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 15.93 | mm | 0.0637 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.95 | mm | 0.0198 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.39 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_4 | focal length | position 4 | 28.29 | mm | 0.113 | printed | TABLE-US-00006 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.72 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_5 | focal length | position 5 | 49.12 | mm | 0.196 | printed | TABLE-US-00006 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.71 | mm | 0.0246 | printed | TABLE-US-00006 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.485 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_1` (calculated 5.12845), `bf_2` (calculated 4.72913), `bf_3` (calculated
  4.90797), `bf_4` (calculated 4.74508), `bf_5` (calculated 4.65823): printed BF differs from the
  paraxial focus of the printed spaces by up to 0.07 mm (printed BF equals the sum of the image-side
  spaces, lens file matches the table).
