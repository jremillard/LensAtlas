# Zoom lens, 13 elements, 10.3 to 48.519 mm, f/3.53 to 5.72

- lens: US10451858B2/table-3
- source: US10451858B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 48.519
- f_number: 3.53 to 5.72
- half_field_deg: 39.76 to 9.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 13 elements and 3 aspheric surfaces. The focal length
is 10.3 to 48.519 mm at f/3.53 to 5.72, with a half field of 39.76 to 9.12 degrees. The table gives
3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.53 | 39.75617 | 1.80638 | 18.74841 | 5.83635 | 1.5 | 4.84649 | 13.3009 |
| 2 | 32 | 5 | 13.57625 | 15.6357 | 4.51318 | 4.7397 | 3.72584 | 16.06454 | 13.300702 |
| 3 | 48.51858 | 5.72 | 9.11928 | 22.37678 | 2.11693 | 5.51292 | 3.97118 | 21.58766 | 13.30067 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 270.7698 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 63.2289 | 4.7857 | 1.58913 / 61.22 | element 2 |
| 3 | -180.7756 | 0.1 | air |  |
| 4 | 38.2772 | 3.3872 | 1.6968 / 55.52 | element 3 |
| 5 | 162.5542 | d5 | air |  |
| 6 | 222.4687 | 0.9 | 1.72916 / 54.61 | element 4 |
| 7 | 8.6817 | 5.3065 | air |  |
| 8 | -19.5238 | 0.9 | 1.6968 / 55.52 | element 5, asphere |
| 9 | 33.5766 | 0.1038 | air |  |
| 10 | 19.7682 | 2.5354 | 1.84666 / 23.8 | element 6 |
| 11 | 434.357 | d11 | air |  |
| 12 | 26.1871 | 1.7281 | 1.58887 / 61.13 | element 7, asphere |
| 13 | -76.6701 | d13 | air |  |
| 14 | infinity | 1.7051 | air | stop |
| 15 | 16.6153 | 0.9002 | 1.834 / 37.18 | element 8 |
| 16 | 9.9827 | 2.6157 | 1.49782 / 82.57 | element 9 |
| 17 | -36.7432 | 1.5 | air |  |
| 18 | 16.2913 | 2.2592 | 1.51823 / 58.82 | element 10 |
| 19 | -17.2434 | 0.9 | 1.85108 / 40.12 | element 11 |
| 20 | -31.3248 | d20 | air | asphere |
| 21 | 28.0868 | 0.9 | 1.90265 / 35.72 | element 12 |
| 22 | 9.2493 | d22 | air |  |
| 23 | -37.3758 | 2.2 | 1.61772 / 49.81 | element 13 |
| 24 | -18.1325 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 2.09316E-05 | -8.10797E-07 | 2.75349E-08 | -4.70299E-10 | 2.6288E-12 |
| 12 | 0 | -4.37334E-05 | 3.04727E-07 | -6.38106E-09 | 0 | 0 |
| 20 | 0 | 2.2874E-05 | -3.19205E-07 | -1.46715E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.30097 | mm | 0.0532 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.75617 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 32 | mm | 0.128 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.30097 | mm | 0.0532 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.57625 deg, position 2 | 8 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 48.51858 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.30097 | mm | 0.0532 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.11928 deg, position 3 | 8 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
