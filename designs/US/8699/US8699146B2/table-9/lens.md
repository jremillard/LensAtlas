# Zoom lens, 8 elements, 5.1 to 49.26 mm, f/3.2 to 5.8

- lens: US8699146B2/table-9
- source: US8699146B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 49.26
- f_number: 3.2 to 5.8
- half_field_deg: 39.1 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 8 elements and 8 aspheric
surfaces. The focal length is 5.1 to 49.26 mm at f/3.2 to 5.8, with a half field of 39.1 to 4.5
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.2 | 39.1 | 0.48 | 13.265 | 3 | 5.569 | 0.587984 |
| 2 | 16 | 4.5 | 13.6 | 11.393 | 4.509 | 5.907 | 8.943 | 0.585239 |
| 3 | 49.26 | 5.8 | 4.5 | 22.413 | 0.4 | 15.264 | 5.606 | 0.582597 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.548 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | 16.132 | 0.342 | air |  |
| 3 | 17.45 | 3.05 | 1.618 / 63.4 | element 2 |
| 4 | -307.365 | d4 | air |  |
| 5 | -1000 | 0.6 | 1.83481 / 42.7 | element 3 |
| 6 | 4.98 | 1.84 | air |  |
| 7 | 23.421 | 0.5 | 1.618 / 63.4 | element 4 |
| 8 | 6.694 | 0.05 | air |  |
| 9 | 6.463 | 1.9 | 1.6355 / 23.6 | element 5, asphere |
| 10 | 46.264 | d10 | air | asphere |
| 11 | infinity | 0.6 | air | stop |
| 12 | 4.342 | 2.039 | 1.497 / 81.6 | element 6, asphere |
| 13 | -11.489 | 0.1 | air | asphere |
| 14 | 39.322 | 1.996 | 1.60641 / 27.2 | element 7, asphere |
| 15 | 6.053 | d15 | air | asphere |
| 16 | 40.757 | 1.45 | 1.54358 / 55.7 | element 8, asphere |
| 17 | -43.271 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.56 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 9.047E-06 | -6.462E-06 | 2.509E-07 | -8.033E-08 |
| 10 | 0 | -5.619E-04 | 1.796E-05 | -2.75E-06 | 0 |
| 12 | -1 | -2.299E-04 | 9.657E-05 | -4.151E-05 | 0 |
| 13 | 0 | 3.297E-04 | -5.819E-04 | 2.994E-05 | 0 |
| 14 | 0 | 1.96E-03 | -7.421E-04 | 7.999E-05 | 0 |
| 15 | 0 | 4.157E-03 | -1.705E-04 | 6.062E-05 | 0 |
| 16 | 0 | -2.828E-04 | -1.38E-04 | 6.287E-06 | -9.165E-08 |
| 17 | 0 | -2.82E-04 | -1.251E-04 | 4.788E-06 | -4.662E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.1 deg, position 1 | 3.59 | mm | 0.0718 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.008 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.6 deg, position 2 | 3.98 | mm | 0.0796 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 49.26 | mm | 0.197 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0246 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.5 deg, position 3 | 3.98 | mm | 0.0796 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
