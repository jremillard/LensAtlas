# Zoom lens, 16 elements, 15.45 to 43.66 mm, f/2.9

- lens: US8913328B2/table-4
- source: US8913328B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 43.66
- f_number: 2.9
- half_field_deg: 17.5 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Four group zoom lens system". It
has 16 elements with spherical surfaces only. The focal length is 15.45 to 43.66 mm at f/2.9, with a
half field of 17.5 to 6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d18 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 2.9 | 17.5 | 1.19 | 10.72 | 6.89 | 0.525839 |
| 2 | 26 | 2.9 | 10.2 | 10.63 | 7.23 | 0.94 | 0.52415 |
| 3 | 43.66 | 2.9 | 6 | 15.9 | 1.49 | 1.4 | 0.532575 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -119.189 | 1.1 | 1.6398 / 34.5 | element 1 |
| 2 | 40.882 | 4.59 | 1.497 / 81.6 | element 2 |
| 3 | -82.262 | 0.1 | air |  |
| 4 | 67.349 | 2.9 | 1.48749 / 70.4 | element 3 |
| 5 | -204.758 | 4.99 | air |  |
| 6 | 25.128 | 3.48 | 1.497 / 81.6 | element 4 |
| 7 | 380.221 | d7 | air |  |
| 8 | -99.86 | 1 | 1.83481 / 42.7 | element 5 |
| 9 | 6.217 | 2 | 1.84666 / 23.8 | element 6 |
| 10 | 20.055 | 0.91 | air |  |
| 11 | -19.872 | 0.8 | 1.72916 / 54.7 | element 7 |
| 12 | 112.744 | d12 | air |  |
| 13 | -54.483 | 1.39 | 1.72916 / 54.7 | element 8 |
| 14 | -25.286 | 0.1 | air |  |
| 15 | 27.72 | 2.26 | 1.48749 / 70.4 | element 9 |
| 16 | -14.911 | 0.8 | 1.84666 / 23.8 | element 10 |
| 17 | -29.157 | 0.24 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 14.325 | 1.41 | 1.497 / 81.6 | element 11 |
| 20 | 77.357 | 0.1 | air |  |
| 21 | 6.966 | 2.36 | 1.618 / 63.4 | element 12 |
| 22 | 42.189 | 0.9 | 1.54814 / 45.8 | element 13 |
| 23 | 4.992 | 4.27 | air |  |
| 24 | 31.994 | 1.67 | 1.7495 / 35 | element 14 |
| 25 | -18.686 | 0.59 | air |  |
| 26 | -9.728 | 0.8 | 1.72342 / 38 | element 15 |
| 27 | 14.85 | 0.2 | air |  |
| 28 | 10.986 | 2.27 | 1.48749 / 70.4 | element 16 |
| 29 | -21.759 | 6.37 | air |  |
| 30 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 31 | infinity | 2.02 | air |  |
| 32 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.00773 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.5 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.013 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.2 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 43.66 | mm | 0.175 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.54 | mm | 0.0218 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.0 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
