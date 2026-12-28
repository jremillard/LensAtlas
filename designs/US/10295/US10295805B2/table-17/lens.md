# Zoom lens, 17 elements, 11.29 to 18.76 mm, f/2.8

- lens: US10295805B2/table-17
- source: US10295805B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.29 to 18.76
- f_number: 2.8
- half_field_deg: 52.6 to 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zooming optical system". It has 17 elements and
3 aspheric surfaces. The focal length is 11.29 to 18.76 mm at f/2.8, with a half field of 52.6 to
36.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d17 | d21 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 11.29 | 2.8 | 52.6 | 14.777 | 3.874 | 7.097 | 36.717531 |
| 2 | 14.01 | 2.8 | 45.3 | 8.274 | 7.69 | 4.599 | 40.768658 |
| 3 | 18.76 | 2.8 | 36.6 | 1.617 | 11.932 | 0.989 | 49.295815 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.468 | 1.91 | 1.65 / 60.2 | element 1 |
| 2 | 25.315 | 0.18 | air |  |
| 3 | 24.421 | 3 | 1.52538 / 56.3 | element 2 |
| 4 | 13.087 | 5.996 | air | asphere |
| 5 | 23.492 | 1.7 | 1.82 / 46 | element 3 |
| 6 | 14.448 | 8.806 | air |  |
| 7 | -33.696 | 1 | 1.81 / 46.5 | element 4 |
| 8 | 17.284 | 5.151 | 1.54 / 46 | element 5 |
| 9 | 173.777 | 0.5 | air |  |
| 10 | 32.066 | 8.236 | 1.54 / 48.6 | element 6 |
| 11 | -18.978 | 1.2 | 1.804 / 46.6 | element 7 |
| 12 | -36.81 | d12 | air |  |
| 13 | 34.521 | 2.701 | 1.85 / 26.5 | element 8 |
| 14 | 18.344 | 4.86 | 1.6 / 38.4 | element 9 |
| 15 | -71.966 | 4.8 | air |  |
| 16 | 78.577 | 2.58 | 1.60342 / 38 | element 10 |
| 17 | -128.192 | d17 | air |  |
| 18 | infinity | 2.895 | air | stop |
| 19 | -33.829 | 1.22 | 1.8 / 47.3 | element 11 |
| 20 | 20.819 | 3.122 | 1.85 / 23.6 | element 12 |
| 21 | 117.441 | d21 | air |  |
| 22 | 24.711 | 6.46 | 1.497 / 81.6 | element 13 |
| 23 | -27.418 | 0.25 | air | asphere |
| 24 | -115.024 | 0.2 | 1.52972 / 42.7 | element 14, asphere |
| 25 | -93.537 | 1.2 | 1.9165 / 31.6 | element 15 |
| 26 | 20.038 | 6.754 | 1.497 / 81.6 | element 16 |
| 27 | -63.727 | 0.15 | air |  |
| 28 | 62.748 | 5.981 | 1.497 / 81.6 | element 17 |
| 29 | -37.225 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 7.372E-06 | -6.609E-08 | 2.142E-10 | -1.228E-12 | 1.55E-15 |
| 23 | 0 | 3.151E-05 | -1.891E-07 | -1.541E-10 | 4.609E-12 | 0 |
| 24 | 0 | 3.123E-06 | -1.923E-07 | -7.272E-11 | 3.649E-12 | 2.509E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.29 | mm | 0.0452 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.72 | mm | 0.147 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.6 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 14.01 | mm | 0.056 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.77 | mm | 0.163 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 45.3 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 18.76 | mm | 0.075 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.3 | mm | 0.197 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 36.6 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
