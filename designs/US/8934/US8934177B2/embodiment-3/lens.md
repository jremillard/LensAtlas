# Zoom lens, 14 elements, 46.35 to 169.75 mm, f/4.12 to 5.77

- lens: US8934177B2/embodiment-3
- source: US8934177B2
- example: Embodiment 3, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.35 to 169.75
- f_number: 4.12 to 5.77
- half_field_deg: 13.29 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Managment Co., Ltd from the patent "Zoom lens system,
interchangeable lens apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The
focal length is 46.35 to 169.75 mm at f/4.12 to 5.77, with a half field of 13.29 to 3.57 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 46.3498 | 4.12039 | 13.293 | 1.314 | 26.7846 | 2.6023 | 24.263 | 1.5 | 15.04967 |
| 2 | 88.7103 | 4.94458 | 6.8442 | 14.9096 | 13.189 | 6.1759 | 17.7843 | 4.4051 | 15.049166 |
| 3 | 169.7501 | 5.7685 | 3.5698 | 27.0551 | 1.0435 | 2.6 | 16.9458 | 8.8195 | 15.047525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.3586 | 4.1439 | 1.48749 / 70.4 | element 1 |
| 2 | -293.249 | 0.15 | air |  |
| 3 | 36.9023 | 1 | 1.85026 / 32.3 | element 2 |
| 4 | 24.73 | 5 | 1.497 / 81.6 | element 3 |
| 5 | 116.9458 | d5 | air |  |
| 6 | 299.485 | 0.8 | 1.8061 / 33.3 | element 4 |
| 7 | 13.1567 | 2.5244 | 1.94595 / 18 | element 5 |
| 8 | 24.7543 | 1.7804 | air |  |
| 9 | -40.0373 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 95.3652 | d10 | air |  |
| 11 | 18.214 | 4.9477 | 1.73077 / 40.5 | element 7, asphere |
| 12 | -254.8119 | 1.7496 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 52.1315 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 12.5104 | 3.6922 | 1.48749 / 70.4 | element 9 |
| 16 | 41.6489 | 1.6 | air |  |
| 17 | 22.312 | 4.853 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -21.7936 | 0.7 | 1.76182 / 26.6 | element 11 |
| 19 | -34.451 | d19 | air |  |
| 20 | 41.835 | 0.7 | 1.7725 / 49.6 | element 12 |
| 21 | 15.8118 | d21 | air |  |
| 22 | -27.3141 | 0.8 | 1.8042 / 46.5 | element 13 |
| 23 | 95.6058 | d23 | air |  |
| 24 | 51.1383 | 4.0438 | 1.84666 / 23.8 | element 14 |
| 25 | -54.8638 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.53017E-05 | -2.77884E-08 | -4.66255E-10 | -1.11845E-11 |
| 12 | 0 | 4.36828E-06 | 5.32333E-08 | -2.5416E-09 | 1.79282E-12 |
| 17 | 0 | -2.1599E-05 | 1.15735E-07 | -4.20116E-09 | 3.761E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.3498 | mm | 0.185 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.05 | mm | 0.0602 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.293 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 88.7103 | mm | 0.355 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.05 | mm | 0.0602 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.8442 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 169.7501 | mm | 0.679 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.05 | mm | 0.0849 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.5698 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
