# Zoom lens, 10 elements, 5.5 to 63.47 mm, f/2.9 to 6.34

- lens: US9581794B2/table-5
- source: US9581794B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 63.47
- f_number: 2.9 to 6.34
- half_field_deg: 40.27 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Zoom lens system". It has 10 elements and 6
aspheric surfaces. The focal length is 5.5 to 63.47 mm at f/2.9 to 6.34, with a half field of 40.27
to 4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.9 | 40.27 | 1 | 19.82 | 3.81 | 5.59 | 1.154219 |
| 2 | 19.1 | 4.09 | 13.47 | 11.63 | 4.75 | 4.87 | 12.56 | 1.147298 |
| 3 | 63.47 | 6.34 | 4 | 22.71 | 1.11 | 29.24 | 7.6 | 1.148381 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.467 | 1 | 2.001 / 29.13 | element 1 |
| 2 | 16.918 | 0.25 | air |  |
| 3 | 17.408 | 4.27 | 1.618 / 63.39 | element 2 |
| 4 | -478.121 | d4 | air |  |
| 5 | -58.014 | 0.7 | 1.83481 / 42.72 | element 3 |
| 6 | 6.588 | 3.18 | air |  |
| 7 | 21.664 | 0.8 | 1.54358 / 55.71 | element 4, asphere |
| 8 | 9.743 | 0.2 | air | asphere |
| 9 | 20.911 | 1.58 | 1.94594 / 17.98 | element 5 |
| 10 | 1430.33 | d10 | air |  |
| 11 | infinity | 0.6 | air | stop in the patent, stop |
| 12 | 8.39 | 1.39 | 1.72916 / 54.67 | 11 in the patent, element 6 |
| 13 | 35.086 | 0.1 | air | 12 in the patent |
| 14 | 6.986 | 2.7 | 1.618 / 63.39 | 13 in the patent, element 7 |
| 15 | 26.343 | 0.63 | 2.001 / 29.13 | 14 in the patent, element 8 |
| 16 | 4.822 | 0.1 | air | 15 in the patent |
| 17 | 4.655 | 1.26 | 1.54358 / 55.71 | 16 in the patent, element 9, asphere |
| 18 | 10.458 | d18 | air | 17 in the patent, asphere |
| 19 | 14.038 | 2.12 | 1.54358 / 55.71 | 18 in the patent, element 10, asphere |
| 20 | -155.263 | d20 | air | 19 in the patent, asphere |
| 21 | infinity | 0.8 | 1.5168 / 64.2 | 20 in the patent |
| 22 | infinity | d22 | air | 21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -2.08516E-03 | 8.8894E-05 | -1.00114E-06 | -5.14422E-08 | 1.35625E-09 |
| 8 | 0 | -2.52533E-03 | 1.06052E-04 | -3.08752E-06 | 3.18295E-08 | 8.67466E-11 |
| 17 | 0 | 7.71615E-04 | 1.47292E-04 | -5.48293E-05 | 1.14044E-05 | -6.86498E-07 |
| 18 | 0 | 2.4618E-03 | 1.74564E-04 | -4.46356E-05 | 1.15431E-05 | -6.99914E-07 |
| 19 | 0 | 3.76761E-05 | -2.00517E-05 | 9.2377E-07 | -2.69752E-08 | 3.77075E-10 |
| 20 | 0 | 7.02921E-05 | -2.57839E-05 | 1.3736E-06 | -4.13046E-08 | 5.54095E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.15 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.27 deg, position 1 | 3.79 | mm | 0.0758 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 19.1 | mm | 0.0764 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.15 | mm | 0.00955 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.47 deg, position 2 | 4.6 | mm | 0.092 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 63.47 | mm | 0.254 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.15 | mm | 0.0317 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.0 deg, position 3 | 4.6 | mm | 0.092 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
