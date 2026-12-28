# Zoom lens, 10 elements, 5.5 to 63.51 mm, f/2.9 to 6.28

- lens: US9581794B2/table-13
- source: US9581794B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 63.51
- f_number: 2.9 to 6.28
- half_field_deg: 40.27 to 4.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Zoom lens system". It has 10 elements and 7
aspheric surfaces. The focal length is 5.5 to 63.51 mm at f/2.9 to 6.28, with a half field of 40.27
to 4.07 degrees. The table gives 3 positions.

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
| 1 | 5.5 | 2.9 | 40.27 | 1 | 21.04 | 3.81 | 6.23 | 1.151025 |
| 2 | 19.1 | 4.27 | 13.45 | 12.52 | 6.15 | 6.53 | 12.92 | 1.147808 |
| 3 | 63.51 | 6.28 | 4.07 | 26.02 | 1.47 | 25.69 | 8.25 | 1.150278 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.096 | 1 | 2.001 / 29.13 | element 1 |
| 2 | 18.939 | 0.25 | air |  |
| 3 | 19.466 | 3.9 | 1.618 / 63.39 | element 2 |
| 4 | -265.62 | d4 | air |  |
| 5 | -81.287 | 0.7 | 1.83481 / 42.72 | element 3 |
| 6 | 6.87 | 2.87 | air |  |
| 7 | 23.11 | 0.8 | 1.54358 / 55.71 | element 4, asphere |
| 8 | 9.176 | 0.14 | air | asphere |
| 9 | 13.228 | 1.58 | 1.94594 / 17.98 | element 5 |
| 10 | 38.281 | d10 | air |  |
| 11 | infinity | 0.6 | air | stop in the patent, stop |
| 12 | 7.476 | 1.39 | 1.72903 / 54.04 | 11 in the patent, element 6, asphere |
| 13 | 14.764 | 0.1 | air | 12 in the patent |
| 14 | 6.288 | 2.5 | 1.618 / 63.39 | 13 in the patent, element 7 |
| 15 | 14.173 | 0.63 | 2.001 / 29.13 | 14 in the patent, element 8 |
| 16 | 4.391 | 0.24 | air | 15 in the patent |
| 17 | 5.196 | 1.26 | 1.54358 / 55.71 | 16 in the patent, element 9, asphere |
| 18 | 74.839 | d18 | air | 17 in the patent, asphere |
| 19 | 29.411 | 2.12 | 1.54358 / 55.71 | 18 in the patent, element 10, asphere |
| 20 | -75.512 | d20 | air | 19 in the patent, asphere |
| 21 | infinity | 0.8 | 1.5168 / 64.2 | 20 in the patent |
| 22 | infinity | d22 | air | 21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | -74.83 | -1.02629E-03 | 4.31567E-05 | -1.03022E-06 | 1.03871E-08 | 0 |
| 8 | -11.327 | -3.53275E-04 | 1.6998E-05 | -4.76578E-07 | 3.44798E-09 | 0 |
| 12 | 0 | -9.71418E-05 | 4.48961E-06 | -1.6274E-07 | 0 | 0 |
| 17 | 0 | 8.84656E-04 | -2.03213E-04 | 6.35024E-05 | -8.83263E-06 | 5.03966E-07 |
| 18 | 0 | 1.59633E-03 | -2.15862E-04 | 7.52643E-05 | -1.05723E-05 | 6.09112E-07 |
| 19 | 0 | -1.25874E-04 | -4.16451E-05 | 3.37612E-06 | -1.17811E-07 | 1.23225E-09 |
| 20 | 0 | -1.51957E-04 | -3.95775E-05 | 3.08306E-06 | -1.04349E-07 | 1.10718E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.15 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.27 deg, position 1 | 3.79 | mm | 0.0758 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 19.1 | mm | 0.0764 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.15 | mm | 0.00955 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.45 deg, position 2 | 4.6 | mm | 0.092 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 63.51 | mm | 0.254 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.15 | mm | 0.0318 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.07 deg, position 3 | 4.6 | mm | 0.092 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
