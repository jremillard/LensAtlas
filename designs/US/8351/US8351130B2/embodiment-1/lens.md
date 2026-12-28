# Zoom lens, 10 elements, 5.05 to 21.78 mm, f/2.87 to 3.9

- lens: US8351130B2/embodiment-1
- source: US8351130B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.05 to 21.78
- f_number: 2.87 to 3.9
- half_field_deg: 34.63 to 10.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 10 elements and 4 aspheric surfaces. The focal length is 5.05 to 21.78 mm at
f/2.87 to 3.9, with a half field of 34.63 to 10.09 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 2.87 | 34.63 | 0.7 | 23.1 | 7.67 | 3.4 | 2.68 | 7.24 |
| 2 | 12.8 | 4.1 | 16.85 | 9.76 | 11.85 | 1.5 | 1.96 | 3.38 | 15.51 |
| 3 | 51.09 | 5.58 | 4.34 | 27.98 | 2.96 | 1.52 | 11.5 | 8.81 | 11.84 |
| 4 | 6.6 | 3.32 | 30.4 | 2.55 | 20.19 | 3.75 | 3.26 | 2.89 | 9.05 |
| 5 | 21.78 | 3.9 | 10.09 | 19.2 | 3.91 | 6.08 | 1.73 | 7.09 | 17.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.8 | 1 | 1.8061 / 33.3 | element 1 |
| 2 | 22.764 | 0.2 | air |  |
| 3 | 19.726 | 4 | 1.59282 / 68.6 | element 2, asphere |
| 4 | -176.534 | d4 | air | asphere |
| 5 | 79.907 | 0.7 | 1.883 / 40.8 | element 3 |
| 6 | 6.933 | 3.4 | air |  |
| 7 | -25.187 | 0.7 | 1.83481 / 42.7 | element 4 |
| 8 | 37.268 | 0.2 | air |  |
| 9 | 15.164 | 1.8 | 1.94595 / 18 | element 5 |
| 10 | 97.721 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 9.29 | 3 | 1.58313 / 59.4 | element 6, asphere |
| 13 | -66.004 | 1.8 | air | asphere |
| 14 | 27.259 | 0.7 | 1.84666 / 23.9 | element 7 |
| 15 | 9.43 | 0.8 | air |  |
| 16 | 18.844 | 2 | 1.48749 / 70.2 | element 8 |
| 17 | -14.45 | 0.3 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 175.842 | 1 | 1.48749 / 70.2 | element 9 |
| 20 | 13.567 | d20 | air |  |
| 21 | 14.017 | 2 | 1.48749 / 70.2 | element 10 |
| 22 | 4258.686 | d22 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.139314 | -2.16938E-06 | 1.16365E-08 | 6.06296E-11 |
| 4 | -17.6207 | 4.07411E-07 | 2.50396E-08 | 3.1954E-13 |
| 12 | -1.81829 | 1.69626E-04 | -1.4748E-06 | 3.16354E-08 |
| 13 | -185.61 | 4.21676E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.63 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.8 | mm | 0.0512 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.77 | mm | 0.0671 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.85 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 51.09 | mm | 0.204 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.1 | mm | 0.0524 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.34 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 6.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 10.31 | mm | 0.0412 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 30.4 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 21.78 | mm | 0.0871 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 18.94 | mm | 0.0758 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 10.09 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.09537), `ih_4` (calculated 3.59371): the printed height
  is that without distortion.
