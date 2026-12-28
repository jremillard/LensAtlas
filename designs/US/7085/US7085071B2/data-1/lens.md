# Zoom lens, 8 elements, 5.005 to 14.599 mm, f/2.74 to 3.99

- lens: US7085071B2/data-1
- source: US7085071B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.005 to 14.599
- f_number: 2.74 to 3.99
- half_field_deg: 32.7 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 8 elements and 4 aspheric
surfaces. The focal length is 5.005 to 14.599 mm at f/2.74 to 3.99, with a half field of 32.7 to
11.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.00506 | 2.7396 | 32.7 | 0.99851 | 7.17869 | 5.81377 | 0.09877 | 1.00032 | 3.73689 |
| 2 | 8.69831 | 3.24 | 18.8 | 4.26725 | 3.90788 | 3.473 | 2.44081 | 1.43048 | 3.30817 |
| 3 | 14.59911 | 3.992 | 11.4 | 6.6801 | 1.49717 | 1.09935 | 4.8131 | 3.23772 | 1.49955 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.6053 | 12.5 | 1.58423 / 30.49 | element 1, asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 9.0934 | 2.8 | 1.6935 / 53.21 | element 2, asphere |
| 4 | -67.6293 | d4 | air |  |
| 5 | -27.5574 | 0.9 | 1.7432 / 49.34 | element 3, asphere |
| 6 | 4.7156 | 0.9525 | air |  |
| 7 | 5.8126 | 1.9 | 1.84666 / 23.78 | element 4 |
| 8 | 10.2732 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 4.9855 | 3.3547 | 1.7432 / 49.34 | element 5, asphere |
| 11 | -40 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 4.4836 | 1.3 | air |  |
| 13 | 51.7818 | 1.8 | 1.6935 / 53.21 | element 7 |
| 14 | -10.8001 | d14 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 7.1465 | 2.3 | 1.6393 / 44.87 | element 8 |
| 17 | 22.4866 | d17 | air |  |
| 18 | infinity | 1.05 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.4542E-04 | -3.8239E-06 | 2.4998E-08 |
| 3 | 0 | -2.8489E-04 | -5.8883E-07 | -1.0797E-08 |
| 5 | 0 | 1.4736E-04 | 1.108E-05 | -2.372E-07 |
| 10 | 0 | -4.4622E-04 | -8.1489E-06 | -7.0861E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.00506 | mm | 0.02 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.7 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.69831 | mm | 0.0348 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.8 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 14.59911 | mm | 0.0584 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.4 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
