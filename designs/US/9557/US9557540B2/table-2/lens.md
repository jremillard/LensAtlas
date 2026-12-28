# Telephoto lens, 19 elements, 294.894 mm, f/4.14

- lens: US9557540B2/table-2
- source: US9557540B2
- example: Table 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294.894
- f_number: 4.14
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Plurality of imaging optical systems and
image pickup apparatus using the same". It has 19 elements with spherical surfaces only. The focal
length is 294.894 mm at f/4.14, with a half field of 2.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.798 | 5.5 | 1.48749 / 70.23 | element 1 |
| 2 | 192.463 | 31.336 | air |  |
| 3 | 67.537 | 11.6 | 1.497 / 81.54 | element 2 |
| 4 | -650.917 | 2 | 1.734 / 51.47 | element 3 |
| 5 | 292.344 | 27.708 | air |  |
| 6 | 86.044 | 2 | 1.834 / 37.16 | element 4 |
| 7 | 41.513 | 9.8 | 1.48749 / 70.23 | element 5 |
| 8 | -234.925 | 1.115 | air |  |
| 9 | 49.5 | 7.9 | 1.43875 / 94.93 | element 6 |
| 10 | -120.588 | 2 | 1.755 / 52.32 | element 7 |
| 11 | 85.25 | 3.176 | air |  |
| 12 | -159.12 | 2 | 1.8044 / 39.59 | element 8 |
| 13 | 185.28 | 3.5 | 1.8081 / 22.76 | element 9 |
| 14 | -182.761 | 2.755 | air |  |
| 15 | infinity | 21.854 | air | stop |
| 16 | 1235.721 | 1.8 | 1.84666 / 23.78 | element 10 |
| 17 | -129.241 | 0.1 | air |  |
| 18 | -129.241 | 1 | 1.713 / 53.87 | element 11 |
| 19 | 32.003 | 22.511 | air |  |
| 20 | 35.348 | 1 | 1.92286 / 18.9 | element 12 |
| 21 | 23.584 | 5.3 | 1.53996 / 59.46 | element 13 |
| 22 | -95.147 | 3.1 | air |  |
| 23 | 210.359 | 3.3 | 1.84666 / 23.78 | element 14 |
| 24 | -34.267 | 0.9 | 1.7725 / 49.6 | element 15 |
| 25 | 26.998 | 3.917 | air |  |
| 26 | -40.458 | 0.8 | 1.72916 / 54.68 | element 16 |
| 27 | 52.932 | 3.3 | air |  |
| 28 | 64.666 | 3.85 | 1.72047 / 34.71 | element 17 |
| 29 | -94.366 | 1.022 | air |  |
| 30 | 53.29 | 8.1 | 1.56732 / 42.82 | element 18 |
| 31 | -28.431 | 1.5 | 1.92286 / 18.9 | element 19 |
| 32 | -43.962 | 33.359218 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294.894 | mm | 1.18 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 33.351 | mm | 0.147 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
