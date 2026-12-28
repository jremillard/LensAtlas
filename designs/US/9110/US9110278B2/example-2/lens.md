# Zoom lens, 16 elements, 11.3 to 23.3 mm, f/4.1

- lens: US9110278B2/example-2
- source: US9110278B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.3 to 23.3
- f_number: 4.1
- half_field_deg: 62.42 to 42.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 16 elements and 5 aspheric surfaces. The focal length is 11.3 to 23.3 mm at
f/4.1, with a half field of 62.42 to 42.88 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d31 |
|---|---|---|---|---|---|
| 1 | 11.3 | 4.1 | 62.42 | 35.63 | 38.811925 |
| 2 | 18 | 4.1 | 50.24 | 11.32 | 52.878268 |
| 3 | 23.3 | 4.1 | 42.88 | 2 | 64.002997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.802 | 3.5 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 36.803 | 11.86 | air | asphere |
| 3 | 49.848 | 3.5 | 1.4971 / 81.6 | element 2 |
| 4 | 19.671 | 10.84 | air | asphere |
| 5 | 139.022 | 2.8 | 1.854 / 40.4 | element 3 |
| 6 | 39.65 | 8.12 | air | asphere |
| 7 | -80.871 | 2 | 1.59522 / 67.7 | element 4 |
| 8 | 38.455 | 4.01 | air |  |
| 9 | -266.681 | 1.7 | 1.59522 / 67.7 | element 5 |
| 10 | 50.285 | 1.73 | air |  |
| 11 | 45.349 | 6.4 | 1.883 / 40.8 | element 6 |
| 12 | -91.148 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 23.627 | 1 | 1.91082 / 35.3 | element 7 |
| 15 | 13.527 | 5.84 | 1.6398 / 34.5 | element 8 |
| 16 | 309.605 | 4.1 | air |  |
| 17 | 70.421 | 4.54 | 1.54814 / 45.8 | element 9 |
| 18 | -24.805 | 0.23 | air |  |
| 19 | -26.417 | 0.9 | 1.91082 / 35.3 | element 10 |
| 20 | 74.786 | 0.15 | air |  |
| 21 | 26.165 | 4.13 | 1.59551 / 39.2 | element 11 |
| 22 | -157.269 | 1.5 | air |  |
| 23 | infinity | 0 | air |  |
| 24 | 66.212 | 0.9 | 1.83481 / 42.7 | element 12 |
| 25 | 13.147 | 4.71 | 1.497 / 81.5 | element 13 |
| 26 | 59.817 | 0.15 | air |  |
| 27 | 21.451 | 6.01 | 1.497 / 81.5 | element 14 |
| 28 | -21.035 | 0.15 | air |  |
| 29 | -37.854 | 0.9 | 1.7725 / 49.6 | element 15 |
| 30 | 14.807 | 6.31 | 1.58313 / 59.4 | element 16 |
| 31 | -52.985 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.21883E-06 | -7.76339E-09 | 7.51576E-12 | -3.97942E-15 | 8.79062E-19 | 0 |
| 2 | 0 | 4.60093E-06 | -2.60654E-09 | 9.70241E-12 | -3.87006E-15 | -3.89386E-18 | 0 |
| 4 | -0.813124 | 1.2902E-05 | -6.01423E-08 | 5.35167E-11 | -6.62488E-14 | 6.40965E-17 | 0 |
| 6 | -3.68713 | 1.69004E-05 | 1.26942E-08 | 2.24261E-10 | -1.06228E-12 | 2.2838E-15 | -7.14368E-20 |
| 31 | 1.32754 | 1.91236E-05 | -2.19431E-09 | 2.90687E-10 | -1.44843E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.82 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.42 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.87 | mm | 0.211 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 50.24 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.99 | mm | 0.256 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.88 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
