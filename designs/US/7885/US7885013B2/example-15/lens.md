# Zoom lens, 9 elements, 5.11 to 49.05 mm, f/3.29 to 6

- lens: US7885013B2/example-15
- source: US7885013B2
- example: Example 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.11 to 49.05
- f_number: 3.29 to 6
- half_field_deg: 40.65 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 9 aspheric surfaces. The focal length is 5.11 to 49.05 mm at
f/3.29 to 6, with a half field of 40.65 to 4.5 degrees. The table gives 5 positions.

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
| 1 | 5.11 | 3.29 | 40.645 | 0.25 | 15.5 | 3.44 | 4 |
| 2 | 8.7 | 4.22 | 23.895 | 3.62 | 11.83 | 8.35 | 3.46 |
| 3 | 15.87 | 4.99 | 13.42 | 8.56 | 8.2 | 12.33 | 3.75 |
| 4 | 28.19 | 5.61 | 7.705 | 13.2 | 5.41 | 15.15 | 3.43 |
| 5 | 49.05 | 6 | 4.5 | 16.42 | 1.4 | 16.86 | 3.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.649 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 19.024 | 3.57 | 1.76802 / 49.24 | element 2 |
| 3 | -131.627 | d3 | air | asphere |
| 4 | -76.902 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.873 | 2.45 | air | asphere |
| 6 | -49.076 | 0.7 | 1.76802 / 49.24 | element 4, asphere |
| 7 | 18.933 | 1.76 | 2.10225 / 16.79 | element 5 |
| 8 | 226.488 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.456 | 2.38 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -19.21 | 0.1 | air | asphere |
| 12 | 5.302 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 27.733 | 0.51 | 2.0033 / 28.27 | element 8 |
| 14 | 3.419 | d14 | air |  |
| 15 | 25.975 | 2.63 | 1.76802 / 49.24 | element 9, asphere |
| 16 | -16.829 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.94392E-06 | 5.89517E-09 | -2.47525E-10 | 1.30153E-12 |
| 4 | 0 | 9.88808E-06 | -2.28574E-06 | 7.63451E-08 | -6.47994E-10 |
| 5 | 0 | 2.28618E-04 | 1.24535E-05 | -5.66191E-07 | 4.2711E-08 |
| 6 | 0 | 3.04014E-04 | -7.11E-07 | 8.93657E-07 | -1.62614E-08 |
| 8 | 0 | -9.92982E-05 | -2.54438E-06 | 4.71636E-07 | -1.9972E-08 |
| 10 | 0 | -6.50584E-04 | -1.72392E-05 | -1.40723E-06 | 4.91904E-08 |
| 11 | 0 | 3.1858E-04 | -1.69612E-05 | -1.30044E-06 | 1.11576E-07 |
| 15 | 0 | 6.38253E-05 | -1.25797E-06 | 0 | 0 |
| 16 | 0 | 8.12873E-05 | -2.41254E-06 | 2.35806E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | TABLE-US-00015 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.46 | mm | 0.0218 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 8.7 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.92 | mm | 0.0197 | printed | TABLE-US-00015 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.895 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 15.87 | mm | 0.0635 | printed | TABLE-US-00015 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.21 | mm | 0.0208 | printed | TABLE-US-00015 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.42 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00015 or the text next to it |
| f_4 | focal length | position 4 | 28.19 | mm | 0.113 | printed | TABLE-US-00015 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.89 | mm | 0.0196 | printed | TABLE-US-00015 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.705 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00015 or the text next to it |
| f_5 | focal length | position 5 | 49.05 | mm | 0.196 | printed | TABLE-US-00015 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.74 | mm | 0.0245 | printed | TABLE-US-00015 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.5 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
