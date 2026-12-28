# Zoom lens, 9 elements, 5.09 to 49.2 mm, f/3.22 to 6

- lens: US7885013B2/example-1
- source: US7885013B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.09 to 49.2
- f_number: 3.22 to 6
- half_field_deg: 40.61 to 4.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.09 to 49.2 mm at f/3.22
to 6, with a half field of 40.61 to 4.48 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 3.22 | 40.61 | 0.18 | 16.03 | 2.81 | 3.98 |
| 2 | 8.84 | 4.16 | 23.615 | 3.42 | 12.14 | 8.01 | 3.33 |
| 3 | 15.85 | 4.92 | 13.43 | 8.37 | 8.57 | 11.62 | 3.64 |
| 4 | 28.34 | 5.67 | 7.695 | 12.73 | 5.7 | 15.18 | 3.32 |
| 5 | 49.2 | 6 | 4.48 | 16.17 | 1.75 | 16.59 | 3.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.448 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 17.142 | 3.62 | 1.7725 / 49.6 | element 2 |
| 3 | -205.108 | d3 | air | asphere |
| 4 | -255.591 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 6.84 | 2.6 | air | asphere |
| 6 | -173.737 | 1.63 | 2.10225 / 16.79 | element 4 |
| 7 | -18.519 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 49.763 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.805 | 2.49 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -19.622 | 0.13 | air | asphere |
| 12 | 5.459 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 37.187 | 0.78 | 2.0033 / 28.27 | element 8 |
| 14 | 3.624 | d14 | air |  |
| 15 | 31.175 | 2.98 | 1.7433 / 49.33 | element 9, asphere |
| 16 | -14.538 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.81891E-06 | 2.74618E-09 | -2.00369E-10 | 1.08689E-12 |
| 4 | 9.661 | -1.41838E-05 | -5.59393E-07 | 1.82188E-08 | -1.50719E-10 |
| 5 | 0.42 | 3.41139E-05 | 5.5248E-06 | -3.10379E-07 | 2.5304E-09 |
| 8 | -1.493 | -3.62339E-04 | -2.3427E-06 | 1.00616E-07 | -6.28966E-09 |
| 10 | 1.006 | -1.09878E-03 | -2.81148E-05 | -2.28722E-06 | 5.34921E-10 |
| 11 | -5.208 | 3.43986E-04 | 9.45047E-06 | -2.32836E-06 | 2.56249E-07 |
| 15 | 0 | 5.71049E-05 | -2.81592E-06 | 0 | 0 |
| 16 | 0 | 1.3103E-04 | -5.22363E-06 | 4.69431E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.43 | mm | 0.0217 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.61 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.84 | mm | 0.0354 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.79 | mm | 0.0192 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.615 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 15.85 | mm | 0.0634 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.43 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 28.34 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.78 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.695 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 49.2 | mm | 0.197 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.65 | mm | 0.0246 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.48 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_2` (calculated 4.75392), `bf_3` (calculated 5.04775), `bf_4` (calculated
  4.71868), `bf_5` (calculated 4.58952): printed BF differs from the paraxial focus of the printed
  spaces by up to 0.07 mm (printed BF equals the sum of the image-side spaces, lens file matches the
  table).
