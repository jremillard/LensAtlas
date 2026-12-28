# Zoom lens, 10 elements, 4.81 to 21.57 mm, f/2.07 to 3.4

- lens: US8351130B2/embodiment-4
- source: US8351130B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.81 to 21.57
- f_number: 2.07 to 3.4
- half_field_deg: 35.95 to 10.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 10 elements and 3 aspheric surfaces. The focal length is 4.81 to 21.57 mm at
f/2.07 to 3.4, with a half field of 35.95 to 10.19 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.81 | 2.07 | 35.95 | 0.7 | 34.03 | 17.38 | 5.52 | 0.87 | 6.94 |
| 2 | 10.55 | 2.98 | 20.17 | 9.02 | 19.23 | 8.75 | 2.68 | 10.19 | 11.87 |
| 3 | 99.99 | 6 | 2.22 | 60.25 | 1.49 | 2.12 | 18.94 | 17.27 | 5.68 |
| 4 | 5.97 | 2.37 | 32.98 | 0.65 | 30.05 | 13.34 | 4.59 | 3.96 | 7.63 |
| 5 | 21.57 | 3.4 | 10.19 | 29.84 | 7.68 | 10.16 | 4.5 | 15.43 | 13.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.857 | 1.3 | 1.8061 / 33.3 | element 1 |
| 2 | 37.83 | 4.5 | 1.497 / 81.5 | element 2 |
| 3 | -141.341 | d3 | air | asphere |
| 4 | 58.929 | 0.8 | 1.883 / 40.8 | element 3 |
| 5 | 9.135 | 4.7 | air |  |
| 6 | -38.148 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 48.83 | 0.2 | air |  |
| 8 | 19.201 | 2 | 1.94595 / 18 | element 5 |
| 9 | 85.832 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 9.165 | 4 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -399.369 | 1.08 | air | asphere |
| 13 | 21.313 | 0.7 | 1.84666 / 23.9 | element 7 |
| 14 | 9.387 | 1.5 | air |  |
| 15 | 62.005 | 2.5 | 1.48749 / 70.2 | element 8 |
| 16 | -13.852 | 0.3 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | -51.666 | 1 | 1.48749 / 70.2 | element 9 |
| 19 | 21.049 | d19 | air |  |
| 20 | 15.276 | 2 | 1.48749 / 70.2 | element 10 |
| 21 | 679.825 | d21 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.1 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -9.59704 | 1.35033E-07 | -8.96886E-10 | 3.50282E-12 |
| 11 | -1.72566 | 1.81602E-04 | -1.20965E-07 | 6.95581E-09 |
| 12 | 2413.31 | 1.1666E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.81 | mm | 0.0192 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.95 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.55 | mm | 0.0422 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.53 | mm | 0.0541 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.17 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 99.99 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.34 | mm | 0.05 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.22 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 5.97 | mm | 0.0239 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 9.29 | mm | 0.0372 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 32.98 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 21.57 | mm | 0.0863 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 15.06 | mm | 0.0602 | printed | TABLE-US-00004 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 10.19 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.10483), `ih_2` (calculated 3.80144), `ih_4` (calculated
  3.51084): the printed height is that without distortion.
