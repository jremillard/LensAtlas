# Telephoto lens, 10 elements, 44.77 mm, f/1.8

- lens: US9158096B2/table-5
- source: US9158096B2
- example: Table 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.77
- f_number: 1.8
- half_field_deg: 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by RICOH IMAGING COMPANY, LTD. from the patent "Large-aperture telephoto lens
system". It has 10 elements with spherical surfaces only. The focal length is 44.77 mm at f/1.8,
with a half field of 6.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.356 | 3.332 | 1.48749 / 70.4 | element 1 |
| 2 | -115.353 | 1.988 | air |  |
| 3 | 37.571 | 3.958 | 1.497 / 81.6 | element 2 |
| 4 | 187.856 | 0.1 | air |  |
| 5 | 17.235 | 4.854 | 1.43875 / 95 | element 3 |
| 6 | 76.924 | 2.833 | air |  |
| 7 | -281.464 | 1 | 1.8 / 29.9 | element 4 |
| 8 | 40.358 | 2.513 | air |  |
| 9 | 19.891 | 0.8 | 1.83481 / 42.7 | element 5 |
| 10 | 9.024 | 4.257 | 1.6516 / 58.5 | element 6 |
| 11 | -110.946 | 2 | air |  |
| 12 | -219.392 | 1.931 | 1.84666 / 23.8 | element 7 |
| 13 | -14.394 | 1 | 1.70154 / 41.2 | element 8 |
| 14 | 8.389 | 3.255 | air |  |
| 15 | infinity | 1.495 | air | stop |
| 16 | 75.119 | 1 | 1.834 / 37.3 | element 9 |
| 17 | 7.087 | 3 | 1.883 / 40.8 | element 10 |
| 18 | -47.869 | 7 | air |  |
| 19 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 20 | infinity | 2.710369 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.77 | mm | 0.179 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.71 | mm | 0.0224 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.2 deg | 5 | mm | 0.1 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
