# Zoom lens, 16 elements, 15.41 to 43.65 mm, f/2.9

- lens: US8913328B2/table-16
- source: US8913328B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.41 to 43.65
- f_number: 2.9
- half_field_deg: 17.6 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Four group zoom lens system". It
has 16 elements with spherical surfaces only. The focal length is 15.41 to 43.65 mm at f/2.9, with a
half field of 17.6 to 6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d7 | d12 | d18 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.41 | 2.9 | 17.6 | 6.22 | 1.12 | 10.53 | 7.23 | 0.5372 |
| 2 | 26 | 2.9 | 10.2 | 4.42 | 12.64 | 7.11 | 1 | 0.531425 |
| 3 | 43.65 | 2.9 | 6 | 4.06 | 18.57 | 1.5 | 1.05 | 0.527114 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -61.575 | 1 | 1.6398 / 34.6 | element 1 |
| 2 | 68.594 | 4.59 | 1.43875 / 95 | element 2 |
| 3 | -48.112 | 0.1 | air |  |
| 4 | 49.828 | 3.12 | 1.48749 / 70.4 | element 3 |
| 5 | -254.458 | d5 | air |  |
| 6 | 28.028 | 3.12 | 1.497 / 81.6 | element 4 |
| 7 | 184.038 | d7 | air |  |
| 8 | -88.25 | 1 | 1.83481 / 42.7 | element 5 |
| 9 | 6.39 | 2 | 1.84666 / 23.8 | element 6 |
| 10 | 20.873 | 0.88 | air |  |
| 11 | -19.969 | 0.8 | 1.72916 / 54.7 | element 7 |
| 12 | 188.406 | d12 | air |  |
| 13 | -111.911 | 1.4 | 1.72916 / 54.7 | element 8 |
| 14 | -29.189 | 0.1 | air |  |
| 15 | 26.449 | 2.47 | 1.48749 / 70.4 | element 9 |
| 16 | -15.427 | 0.8 | 1.84666 / 23.8 | element 10 |
| 17 | -31.044 | 0.24 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 14.211 | 1.41 | 1.497 / 81.6 | element 11 |
| 20 | 96.066 | 0.12 | air |  |
| 21 | 6.943 | 2.31 | 1.618 / 63.4 | element 12 |
| 22 | 35.507 | 0.9 | 1.54814 / 45.8 | element 13 |
| 23 | 5.015 | 4.27 | air |  |
| 24 | 26.408 | 1.64 | 1.66446 / 35.8 | element 14 |
| 25 | -19.641 | 0.72 | air |  |
| 26 | -9.068 | 0.8 | 1.72342 / 38 | element 15 |
| 27 | 14.824 | 0.15 | air |  |
| 28 | 11.075 | 2.26 | 1.48749 / 70.4 | element 16 |
| 29 | -20.783 | 5.03 | air |  |
| 30 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 31 | infinity | 2.02 | air |  |
| 32 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.41 | mm | 0.0616 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.54 | mm | 0.00771 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.6 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.013 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.2 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 43.65 | mm | 0.175 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0218 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.0 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
