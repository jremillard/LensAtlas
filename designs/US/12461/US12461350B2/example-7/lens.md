# Zoom lens, 17 elements, 24.719 to 116.376 mm, f/4.02 to 3.93

- lens: US12461350B2/example-7
- source: US12461350B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.719 to 116.376
- f_number: 4.02 to 3.93
- half_field_deg: 43.22 to 9.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 17 elements and 3 aspheric surfaces. The focal length
is 24.719 to 116.376 mm at f/4.02 to 3.93, with a half field of 43.22 to 9.86 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.719 | 4.021 | 43.2175 | 1.5 | 24.282 | 2.794 | 13.774 | 31.982154 |
| 2 | 49.998 | 4.002 | 22.07034 | 18.887 | 10.191 | 9.964 | 6.61 | 42.521515 |
| 3 | 116.376 | 3.926 | 9.858 | 47.293 | 1.5 | 14.559 | 2 | 53.982648 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 283.5229 | 1.2 | 1.92977 / 22.73 | element 1 |
| 2 | 119.3566 | 7.614 | 1.62731 / 59.3 | element 2 |
| 3 | -306.6234 | 0.1 | air |  |
| 4 | 58.2419 | 5.694 | 1.68348 / 54.8 | element 3 |
| 5 | 112.1247 | d5 | air |  |
| 6 | 61.1639 | 1.05 | 1.95375 / 32.33 | element 4, asphere |
| 7 | 16.7682 | 6.528 | air |  |
| 8 | -48.0056 | 1.2 | 1.63405 / 48.62 | element 5 |
| 9 | 36.1607 | 0.072 | air |  |
| 10 | 37.5381 | 6.174 | 1.83903 / 22.53 | element 6 |
| 11 | -39.8053 | 0.669 | air |  |
| 12 | -28.1171 | 1.2 | 1.63986 / 47.96 | element 7 |
| 13 | -1914.8873 | d13 | air | asphere |
| 14 | 41.4516 | 3.732 | 1.61902 / 50.46 | element 8 |
| 15 | -97.1656 | 0.1 | air |  |
| 16 | infinity | 0.1 | air | stop |
| 17 | 38.226 | 1.2 | 1.93576 / 24.59 | element 9 |
| 18 | 18.3463 | 5.602 | 1.49832 / 82.3 | element 10 |
| 19 | -204.0101 | 0.1 | air |  |
| 20 | 49.2905 | 3.065 | 1.60827 / 51.93 | element 11 |
| 21 | -274.5974 | d21 | air |  |
| 22 | -35.1525 | 3.773 | 1.92286 / 20.88 | element 12 |
| 23 | -18.1573 | 1.2 | 1.68125 / 44.03 | element 13 |
| 24 | -141.1201 | 2.206 | air |  |
| 25 | -61.1886 | 1.2 | 1.69645 / 42.85 | element 14 |
| 26 | 410.7714 | d26 | air |  |
| 27 | 119.4429 | 5.772 | 1.49782 / 82.57 | element 15, asphere |
| 28 | -24.7394 | 0.1 | air |  |
| 29 | 77.722 | 7.049 | 1.69374 / 43.05 | element 16 |
| 30 | -23.5357 | 6.167 | 1.89452 / 29.31 | element 17 |
| 31 | 91.795 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.24E-06 | -1.15E-08 | 3.02E-11 | -8.79E-14 |
| 13 | 0 | -1.43E-05 | -1.33E-08 | -5.1E-11 | 0 |
| 27 | 0 | -1.47E-05 | 1.13E-08 | -2.76E-11 | 4.12E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.719 | mm | 0.0989 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 31.983 | mm | 0.128 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.2175 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 49.998 | mm | 0.2 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.52 | mm | 0.17 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.07034 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 116.376 | mm | 0.466 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.98 | mm | 0.216 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.858 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
