# Zoom lens, 11 elements, 5.15 to 137.95 mm, f/2.87 to 5.36

- lens: US8331034B2/embodiment-2
- source: US8331034B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.15 to 137.95
- f_number: 2.87 to 5.36
- half_field_deg: 37.8 to 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.15 to 137.95
mm at f/2.87 to 5.36, with a half field of 37.8 to 1.59 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.87 | 37.8 | 0.7 | 31.03 | 10.04 | 4.14 | 3.44 | 8.97 |
| 2 | 8.75 | 3.34 | 24.7 | 5.22 | 18.99 | 7.04 | 4.11 | 4.33 | 12.82 |
| 3 | 26.81 | 3.87 | 8.17 | 27.37 | 4.99 | 8.2 | 1.74 | 4.81 | 22.51 |
| 4 | 137.95 | 5.36 | 1.59 | 47.09 | 1.71 | 1.31 | 7.15 | 16.58 | 9.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.182 | 1.3 | 1.8061 / 33.3 | element 1 |
| 2 | 40.624 | 4.45 | 1.497 / 81.5 | element 2 |
| 3 | -170.485 | 0.15 | air |  |
| 4 | 34.906 | 3.03 | 1.48749 / 70.2 | element 3 |
| 5 | 119.592 | d5 | air |  |
| 6 | 173.754 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 8.185 | 4.05 | air |  |
| 8 | -27.621 | 0.65 | 1.713 / 53.9 | element 5 |
| 9 | 38.562 | 0.15 | air |  |
| 10 | 16.494 | 1.88 | 1.94595 / 18 | element 6 |
| 11 | 60.078 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.219 | 2.84 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -108.583 | 2.3 | air | asphere |
| 15 | 20.56 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 8.647 | 0.81 | air |  |
| 17 | 25.715 | 1.83 | 1.48749 / 70.2 | element 9 |
| 18 | -20.447 | d18 | air |  |
| 19 | -484.878 | 0.7 | 1.48749 / 70.2 | element 10 |
| 20 | 21.397 | d20 | air |  |
| 21 | 15.939 | 1.6 | 1.48749 / 70.2 | element 11 |
| 22 | 420.512 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.292836 | -6.68119E-05 | -4.40175E-08 | -2.6321E-09 |
| 14 | -10.0023 | 5.42174E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.8 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.75 | mm | 0.035 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.85 | mm | 0.0554 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.7 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 26.81 | mm | 0.107 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 23.54 | mm | 0.0942 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.17 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 137.95 | mm | 0.552 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 10.17 | mm | 0.069 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 1.59 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
