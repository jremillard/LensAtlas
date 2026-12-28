# Zoom lens, 16 elements, 4.43 to 346.51 mm, f/2.75 to 6.83

- lens: US12313826B2/example-8
- source: US12313826B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 346.51
- f_number: 2.75 to 6.83
- half_field_deg: 43.25 to 0.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 16 elements and 3 aspheric surfaces. The focal length
is 4.43 to 346.51 mm at f/2.75 to 6.83, with a half field of 43.25 to 0.65 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d23 | d26 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.746 | 43.249 | 0.75 | 58.597 | 1 | 8.328 | 9.314 | 0.400037 |
| 2 | 13.187 | 3.489 | 16.75 | 29.576 | 27.038 | 10.725 | 7.495 | 6.709 | 0.400133 |
| 3 | 346.51 | 6.835 | 0.6495 | 96.457 | 1.75 | 20.681 | 24.39 | 1.392 | 0.405714 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 635.18304 | 2.3 | 1.7859 / 44.17 | element 1 |
| 2 | 88.21131 | 7.5 | 1.437 / 95.1 | element 2 |
| 3 | -295.14033 | 0.1 | air |  |
| 4 | 87.8257 | 6.1 | 1.49782 / 82.57 | element 3 |
| 5 | 1219.6567 | 0.1 | air |  |
| 6 | 90.98562 | 4.7 | 1.49782 / 82.57 | element 4 |
| 7 | 353.9211 | d7 | air |  |
| 8 | 61.45834 | 1 | 1.83481 / 42.73 | element 5 |
| 9 | 11.78636 | 5.7 | air |  |
| 10 | -21.52038 | 0.8 | 1.83481 / 42.73 | element 6 |
| 11 | 108.15181 | 0.1 | air |  |
| 12 | 28.80632 | 3.15 | 1.92286 / 20.88 | element 7 |
| 13 | -40.21061 | 1.09 | air |  |
| 14 | -18.76071 | 0.7 | 1.65167 / 56.24 | element 8 |
| 15 | 322.64495 | d15 | air |  |
| 16 | infinity | 0.75 | air | stop |
| 17 | 12.55338 | 3 | 1.55332 / 71.68 | element 9, asphere |
| 18 | -98.92515 | 2.6 | air | asphere |
| 19 | 23.66805 | 1 | 1.90366 / 31.31 | element 10 |
| 20 | 12.2704 | 1.75 | air |  |
| 21 | 16.93839 | 0.5 | 1.7859 / 44.17 | element 11 |
| 22 | 11.18664 | 3.5 | 1.49782 / 82.57 | element 12 |
| 23 | -27.12612 | d23 | air |  |
| 24 | -553.37396 | 2.5 | 1.53172 / 48.78 | element 13 |
| 25 | -25.28953 | 0.5 | 1.49782 / 82.57 | element 14 |
| 26 | 15.03788 | d26 | air |  |
| 27 | 18.69956 | 2.1 | 1.58913 / 61.22 | element 15, asphere |
| 28 | -19.90834 | 0.5 | 1.71736 / 29.57 | element 16 |
| 29 | -53.24372 | d29 | air |  |
| 30 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 31 | infinity | 0.85 | air |  |
| 32 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -3.03829E-05 | -3.11384E-07 | 8.41204E-09 | 0 |
| 18 | 0 | 5.13608E-05 | -3.72416E-07 | 1.42105E-08 | -5.31468E-11 |
| 27 | 0 | -7.86909E-06 | 2.69411E-07 | -4.51379E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.249 deg, position 1 | 3.35 | mm | 0.067 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 13.187 | mm | 0.0527 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 346.51 | mm | 1.39 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.173 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
