# Zoom lens, 11 elements, 4.41 to 65.06 mm, f/2.42 to 5.6

- lens: US8649106B2/embodiment-3
- source: US8649106B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.41 to 65.06
- f_number: 2.42 to 5.6
- half_field_deg: 44.84 to 3.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the zoom lens". It has 11 elements and 3 aspheric surfaces. The focal length is 4.41 to 65.06
mm at f/2.42 to 5.6, with a half field of 44.84 to 3.34 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.41 | 2.42 | 44.84 | 0.8 | 21.32 | 10.06 | 2.82 | 2.58 | 4.99 |
| 2 | 16.02 | 3.32 | 13.52 | 17.58 | 3.77 | 4.32 | 4.47 | 2.66 | 11.11 |
| 3 | 32.38 | 4.32 | 6.8 | 25.28 | 1.41 | 0.6 | 6.35 | 4.8 | 16.03 |
| 4 | 65.06 | 5.6 | 3.34 | 36.17 | 1.16 | 0.36 | 7.91 | 21.97 | 4.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.923 | 2.74 | 1.843 / 53.9 | element 1 |
| 2 | -337.606 | 1 | 1.94595 / 18 | element 2 |
| 3 | 272.901 | d3 | air |  |
| 4 | 154.746 | 0.9 | 1.85135 / 40.1 | element 3 |
| 5 | 7.76 | 5.11 | air | asphere |
| 6 | -20.423 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 58.169 | 0.4 | air |  |
| 8 | 26.569 | 2.11 | 1.92286 / 18.9 | element 5 |
| 9 | -62.088 | d9 | air |  |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 8.524 | 2.63 | 1.58313 / 59.4 | element 6, asphere |
| 13 | -72.381 | 1.8 | air | asphere |
| 14 | 23.478 | 0.7 | 1.80518 / 25.4 | element 7 |
| 15 | 7.651 | 0.33 | air |  |
| 16 | 10.417 | 2.49 | 1.48749 / 70.2 | element 8 |
| 17 | -16.711 | d17 | air |  |
| 18 | 54.045 | 0.7 | 1.48749 / 70.2 | element 9 |
| 19 | 9.294 | d19 | air |  |
| 20 | 12.782 | 2.07 | 1.497 / 81.5 | element 10 |
| 21 | -161.745 | 0.7 | 1.72825 / 28.5 | element 11 |
| 22 | 178.244 | d22 | air |  |
| 23 | infinity | 0.8 | 1.49831 / 65.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.120708 | -7.74415E-06 | 0 | 0 | 0 |
| 12 | -0.324251 | -6.10573E-05 | 7.82703E-08 | -1.44231E-08 | 2.62605E-10 |
| 13 | 0.590971 | 1.41351E-04 | -8.11089E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.53 | mm | 0.0261 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.84 deg, position 1 | 3.5 | mm | 0.07 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.02 | mm | 0.0641 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.65 | mm | 0.0506 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.52 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 32.38 | mm | 0.13 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 17.56 | mm | 0.0702 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.8 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 65.06 | mm | 0.26 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.12 | mm | 0.0325 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 3.34 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, stop.
