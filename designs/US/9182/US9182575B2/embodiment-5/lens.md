# Zoom lens, 7 elements, 4.267 to 20.475 mm, f/2.99 to 6.29

- lens: US9182575B2/embodiment-5
- source: US9182575B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.267 to 20.475
- f_number: 2.99 to 6.29
- half_field_deg: 41.06 to 10.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 7 elements and 3 aspheric surfaces. The focal length is
4.267 to 20.475 mm at f/2.99 to 6.29, with a half field of 41.06 to 10.04 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.2668 | 2.99449 | 41.0556 | 11.8326 | 1.7085 | 3.9935 | 1.02162 |
| 2 | 10.4194 | 5.07586 | 19.5893 | 2.5052 | 7.7422 | 5.4718 | 1.02626 |
| 3 | 20.4753 | 6.29349 | 10.0393 | 0.15 | 23.0251 | 1.8315 | 1.016562 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.599 | 0.3 | 1.883 / 40.8 | element 1, asphere |
| 2 | 4.572 | 1.87 | air | asphere |
| 3 | 7.15 | 1.6 | 1.92287 / 18.9 | element 2 |
| 4 | 11.328 | d4 | air |  |
| 5 | 4.236 | 2 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 9.394 | 0.5 | 1.64769 / 33.8 | element 4 |
| 7 | 3.671 | 0.48 | air |  |
| 8 | 8.251 | 0.5 | 1.76183 / 26.5 | element 5 |
| 9 | 4.053 | 2 | 1.60311 / 60.6 | element 6 |
| 10 | -11.607 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 48.099 | 1.6 | 1.60311 / 60.6 | element 7 |
| 13 | -28.053 | d13 | air |  |
| 14 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.17331E-04 | -5.7476E-06 | 5.32242E-08 | 7.72352E-10 | 2.59391E-11 | 3.03642E-13 | -1.87017E-14 |
| 2 | -1.47346 | 1.50049E-03 | 1.66066E-06 | 1.22327E-07 | -1.49908E-09 | -1.13887E-10 | 6.9781E-12 | 1.72221E-12 |
| 5 | -0.390818 | -1.15574E-04 | -1.47326E-07 | -5.3048E-07 | 6.29464E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2668 | mm | 0.0171 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.02162 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.0556 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 10.4194 | mm | 0.0417 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.02626 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.5893 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 20.4753 | mm | 0.0819 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.01656 | mm | 0.0102 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.0393 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
