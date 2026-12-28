# Zoom lens, 12 elements, 56.6 to 194 mm, f/4.12 to 5.86

- lens: US10317654B2/table-2
- source: US10317654B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.6 to 194
- f_number: 4.12 to 5.86
- half_field_deg: 14.25 to 4.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and variable magnification optical system manufacturing method". It has 12 elements with
spherical surfaces only. The focal length is 56.6 to 194 mm at f/4.12 to 5.86, with a half field of
14.25 to 4.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 56.6 | 4.12 | 14.25 | 3 | 34.644 | 7.717 | 39.020465 |
| 2 | 135 | 5.03 | 5.83 | 31.28 | 12.104 | 12.876 | 52.663784 |
| 3 | 194 | 5.86 | 4.06 | 36.518 | 1.5 | 12.53 | 65.842888 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.095 | 1.5 | 1.80518 / 25.45 | element 1 |
| 2 | 41.791 | 7.123 | 1.58913 / 61.22 | element 2 |
| 3 | -386.418 | d3 | air |  |
| 4 | 479.014 | 3.954 | 1.80518 / 25.45 | element 3 |
| 5 | -32.519 | 1.1 | 1.72916 / 54.61 | element 4 |
| 6 | 59.138 | 3.181 | air |  |
| 7 | -37.896 | 1.1 | 1.804 / 46.6 | element 5 |
| 8 | 743.156 | d8 | air |  |
| 9 | 114.932 | 2.9 | 1.49782 / 82.57 | element 6 |
| 10 | -47.146 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 32.029 | 4.395 | 1.603 / 65.44 | element 7 |
| 13 | -34.3 | 1.1 | 1.80518 / 25.45 | element 8 |
| 14 | -459.609 | 15.385 | air |  |
| 15 | -63.416 | 3.199 | 1.85026 / 32.35 | element 9 |
| 16 | -16.491 | 1.1 | 1.755 / 52.34 | element 10 |
| 17 | 44.329 | 5.586 | air |  |
| 18 | 92.872 | 2.697 | 1.71999 / 50.26 | element 11 |
| 19 | -40.382 | 8.116 | air |  |
| 20 | -22 | 1.4 | 1.801 / 34.92 | element 12 |
| 21 | -35.076 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.01 | mm | 0.156 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.25 deg, position 1 | 14 | mm | 0.28 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.66 | mm | 0.211 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.83 | mm | 0.263 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
