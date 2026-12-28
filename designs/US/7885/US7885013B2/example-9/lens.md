# Zoom lens, 9 elements, 5.11 to 49.04 mm, f/3.35 to 6

- lens: US7885013B2/example-9
- source: US7885013B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.11 to 49.04
- f_number: 3.35 to 6
- half_field_deg: 40.52 to 4.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.11 to 49.04 mm at
f/3.35 to 6, with a half field of 40.52 to 4.48 degrees. The table gives 5 positions.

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
| 1 | 5.11 | 3.35 | 40.525 | 0.24 | 15.5 | 3.6 | 4.03 |
| 2 | 8.76 | 4.3 | 23.83 | 3.7 | 11.75 | 8.64 | 3.43 |
| 3 | 15.96 | 5.16 | 13.335 | 8.89 | 8.65 | 12.99 | 3.11 |
| 4 | 28.39 | 5.72 | 7.63 | 13.71 | 5.56 | 15.5 | 3.16 |
| 5 | 49.04 | 6 | 4.48 | 17.14 | 1.48 | 16.66 | 3.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.824 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 19.346 | 3.57 | 1.76802 / 49.24 | element 2 |
| 3 | -154.401 | d3 | air | asphere |
| 4 | -128.26 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.303 | 2.5 | air | asphere |
| 6 | -279.38 | 0.7 | 1.72916 / 54.68 | element 4 |
| 7 | 18.472 | 1.06 | 2.10225 / 16.79 | element 5 |
| 8 | 76.616 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.755 | 2.38 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -18.998 | 0.1 | air | asphere |
| 12 | 5.34 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 22.667 | 0.51 | 2.0033 / 28.27 | element 8 |
| 14 | 3.587 | d14 | air |  |
| 15 | 22.674 | 2.63 | 1.76802 / 49.24 | element 9, asphere |
| 16 | -20.422 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.12229E-06 | 9.11239E-09 | -2.77095E-10 | 1.37494E-12 |
| 4 | 0 | -1.91222E-05 | -8.95933E-07 | 3.48869E-08 | -3.07714E-10 |
| 5 | 0 | 1.45289E-04 | 1.20898E-05 | -5.45063E-07 | 5.13417E-09 |
| 8 | 0 | -2.92513E-04 | -2.92168E-06 | 1.95347E-07 | -4.0286E-09 |
| 10 | 0 | -5.66147E-04 | -5.92936E-06 | -1.97982E-06 | 1.47438E-07 |
| 11 | 0 | 3.01744E-04 | 4.10563E-06 | -3.6496E-06 | 3.09816E-07 |
| 15 | 0 | 4.35091E-05 | -2.12004E-06 | 0 | 0 |
| 16 | 0 | 5.32277E-05 | -4.48825E-06 | 4.8377E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.49 | mm | 0.022 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.525 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 8.76 | mm | 0.035 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.89 | mm | 0.0196 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.83 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 15.96 | mm | 0.0638 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.57 | mm | 0.0183 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.335 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| f_4 | focal length | position 4 | 28.39 | mm | 0.114 | printed | TABLE-US-00009 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.61 | mm | 0.0184 | printed | TABLE-US-00009 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.63 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| f_5 | focal length | position 5 | 49.04 | mm | 0.196 | printed | TABLE-US-00009 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.67 | mm | 0.0245 | printed | TABLE-US-00009 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.48 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_5` (calculated 4.64346): printed BF differs from the paraxial focus of the
  printed spaces by up to 0.07 mm (printed BF equals the sum of the image-side spaces, lens file
  matches the table).
