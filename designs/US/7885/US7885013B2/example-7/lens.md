# Zoom lens, 9 elements, 5.11 to 49.06 mm, f/3.27 to 6

- lens: US7885013B2/example-7
- source: US7885013B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.11 to 49.06
- f_number: 3.27 to 6
- half_field_deg: 40.09 to 4.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.11 to 49.06 mm at
f/3.27 to 6, with a half field of 40.09 to 4.49 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.11 | 3.27 | 40.085 | 0.18 | 16.03 | 0.11 | 3.03 | 4.01 |
| 2 | 8.74 | 4.16 | 23.705 | 3.42 | 12.06 | 0.21 | 7.84 | 3.4 |
| 3 | 15.91 | 5.05 | 13.355 | 8.11 | 8.4 | 0.32 | 11.83 | 3.34 |
| 4 | 28.38 | 5.7 | 7.665 | 12.68 | 5.72 | 0.28 | 15.27 | 3.16 |
| 5 | 49.06 | 6 | 4.49 | 16.18 | 1.74 | 0.26 | 16.48 | 3.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.246 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 17.504 | 3.62 | 1.7725 / 49.6 | element 2 |
| 3 | -153.282 | d3 | air | asphere |
| 4 | -305.214 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 6.969 | 2.49 | air | asphere |
| 6 | -113.524 | 1.41 | 2.10225 / 16.79 | element 4 |
| 7 | -17.342 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 47.705 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.785 | 2.49 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -18.928 | d11 | air | asphere |
| 12 | 5.454 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 39.519 | 0.75 | 2.0033 / 28.27 | element 8 |
| 14 | 3.569 | d14 | air |  |
| 15 | 23.547 | 2.89 | 1.7433 / 49.33 | element 9, asphere |
| 16 | -15.63 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.4444E-06 | -8.33092E-09 | -3.71821E-11 | 2.91551E-13 |
| 4 | 9.661 | -4.32718E-05 | -6.38714E-07 | 1.71954E-08 | -9.58527E-11 |
| 5 | 0.42 | 4.73224E-05 | 4.90359E-06 | -3.23846E-07 | -8.16179E-09 |
| 8 | -1.493 | -3.78547E-04 | -4.88735E-06 | 4.57516E-07 | -1.06817E-08 |
| 10 | 1.107 | -1.22603E-03 | -4.54873E-05 | -1.89979E-06 | -8.94718E-08 |
| 11 | -5.742 | 2.69445E-04 | -1.08481E-05 | -9.14413E-07 | 1.47216E-07 |
| 15 | 0 | 7.97694E-05 | -1.04934E-06 | 0 | 0 |
| 16 | 0 | 1.25993E-04 | -1.93046E-06 | 1.76452E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.47 | mm | 0.0219 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.085 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 8.74 | mm | 0.035 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.86 | mm | 0.0194 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.705 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 15.91 | mm | 0.0636 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.355 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_4 | focal length | position 4 | 28.38 | mm | 0.114 | printed | TABLE-US-00007 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.62 | mm | 0.0185 | printed | TABLE-US-00007 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.665 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_5 | focal length | position 5 | 49.06 | mm | 0.196 | printed | TABLE-US-00007 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.72 | mm | 0.0245 | printed | TABLE-US-00007 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.49 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_4` (calculated 4.57505), `bf_5` (calculated 4.66645): printed BF differs
  from the paraxial focus of the printed spaces by up to 0.07 mm (printed BF equals the sum of the
  image-side spaces, lens file matches the table).
