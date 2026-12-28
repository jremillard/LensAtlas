# Zoom lens, 12 elements, 45.399 to 143.999 mm, f/4.16 to 5.73

- lens: US9250423B2/embodiment-6
- source: US9250423B2
- example: Embodiment 6, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.399 to 143.999
- f_number: 4.16 to 5.73
- half_field_deg: 13.47 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 12 elements and 2 aspheric
surfaces. The focal length is 45.399 to 143.999 mm at f/4.16 to 5.73, with a half field of 13.47 to
4.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 45.3994 | 4.16058 | 13.4748 | 6.1496 | 17.4167 | 1.5503 | 17.6337 | 0.7798 |
| 2 | 80.5639 | 5.24377 | 7.5784 | 20.899 | 7.5815 | 4.0892 | 18.1995 | 7.5101 |
| 3 | 143.9985 | 5.72593 | 4.2741 | 43.9473 | 0.7104 | 1.6689 | 23.8502 | 11.1508 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.5716 | 1.1 | 1.8061 / 33.3 | element 1 |
| 2 | 34.0614 | 4.1936 | 1.5168 / 64.2 | element 2 |
| 3 | -267.7579 | d3 | air |  |
| 4 | -137.8821 | 0.7 | 1.8061 / 33.3 | element 3 |
| 5 | 16.2485 | 2.2436 | 1.94595 / 18 | element 4 |
| 6 | 54.0338 | 1.1229 | air |  |
| 7 | -55.9824 | 0.7 | 1.72825 / 28.3 | element 5 |
| 8 | 76.0743 | d8 | air |  |
| 9 | 20.8077 | 3.0412 | 1.80998 / 40.9 | element 6 |
| 10 | -109.5218 | 0.2684 | air | asphere |
| 11 | 13.9592 | 3.5218 | 1.72916 / 54.7 | element 7 |
| 12 | -161.9473 | 1.4575 | 2.001 / 29.1 | element 8 |
| 13 | 11.2065 | 3.6753 | air |  |
| 14 | infinity | 2.5127 | air | stop |
| 15 | 23.5497 | 1.8235 | 1.55332 / 71.7 | element 9 |
| 16 | -92.8783 | d16 | air | asphere |
| 17 | 41.0017 | 0.6 | 1.7725 / 49.6 | element 10 |
| 18 | 17.4989 | d18 | air |  |
| 19 | -23.2937 | 0.7 | 1.48749 / 70.4 | element 11 |
| 20 | -56.8192 | d20 | air |  |
| 21 | -67.5321 | 2.2042 | 1.84666 / 23.8 | element 12 |
| 22 | -27.7449 | 18.505 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.30763E-05 | -2.39796E-09 | -2.74094E-10 | 1.68008E-12 |
| 16 | 0 | 1.04325E-05 | -1.48885E-07 | 5.14584E-09 | -5.08728E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.3994 | mm | 0.182 | printed | TABLE-US-00022 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.4748 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 80.5639 | mm | 0.322 | printed | TABLE-US-00022 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.5784 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 143.9985 | mm | 0.576 | printed | TABLE-US-00022 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2741 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
