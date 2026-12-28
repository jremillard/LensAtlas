# Zoom lens, 7 elements, 3.71 to 23 mm, f/2.73 to 6.96

- lens: US8873158B2/embodiment-2
- source: US8873158B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 23
- f_number: 2.73 to 6.96
- half_field_deg: 48.4 to 9.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 4 aspheric surfaces. The focal length is 3.71 to 23 mm at f/2.73
to 6.96, with a half field of 48.4 to 9.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.73 | 48.4 | 16.43 | 3.24 | 3.18 |
| 2 | 11.38 | 4.72 | 19.36 | 3.59 | 12.14 | 3.1 |
| 3 | 23 | 6.96 | 9.65 | 0.45 | 25.49 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.832 | 1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.532 | 1.71 | air | asphere |
| 3 | 9.187 | 1.7 | 2.14352 / 17.8 | element 2 |
| 4 | 15.592 | d4 | air |  |
| 5 | 5.84 | 1.5 | 1.84954 / 40.1 | element 3, asphere |
| 6 | 39.435 | 0.2 | air |  |
| 7 | 7.635 | 1.3 | 1.804 / 46.6 | element 4 |
| 8 | -24.443 | 0.4 | 2.00069 / 25.5 | element 5 |
| 9 | 4.418 | 0.81 | air |  |
| 10 | 30.828 | 1 | 1.7725 / 49.6 | element 6 |
| 11 | -12.982 | 0.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -57.286 | 1.6 | 1.85135 / 40.1 | element 7, asphere |
| 14 | -15.718 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 28.574 | 4.88252E-05 | 2.26281E-06 | -2.20405E-08 | 3.86222E-11 | 6.15933E-13 |
| 2 | -2.12045 | 1.13127E-03 | -1.43808E-05 | 5.91585E-07 | -6.9987E-09 | -9.44669E-11 |
| 5 | -0.18734 | -2.68563E-04 | -6.31462E-06 | 1.13177E-07 | -1.92335E-08 | 0 |
| 13 | -86.9856 | -3.2162E-05 | -9.7485E-06 | 4.74513E-07 | -8.69199E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.4 deg, position 1 | 2.98 | mm | 0.0596 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.38 | mm | 0.0455 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.02 | mm | 0.0161 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.36 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 23 | mm | 0.092 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.65 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_2` (calculated 3.99289), `bf_3` (calculated 3.80274): BF is d14 +
  0.8/1.51633 + d16 as printed; the paraxial focus of the rounded data differs slightly.
