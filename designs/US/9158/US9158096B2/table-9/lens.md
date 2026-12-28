# Telephoto lens, 10 elements, 44.72 mm, f/1.8

- lens: US9158096B2/table-9
- source: US9158096B2
- example: Table 9, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.72
- f_number: 1.8
- half_field_deg: 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by RICOH IMAGING COMPANY, LTD. from the patent "Large-aperture telephoto lens
system". It has 10 elements with spherical surfaces only. The focal length is 44.72 mm at f/1.8,
with a half field of 6.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.904 | 1 | 1.8042 / 46.5 | element 1 |
| 2 | 21.194 | 0.268 | air |  |
| 3 | 21.595 | 5.244 | 1.48749 / 70.4 | element 2 |
| 4 | 146.538 | 0.2 | air |  |
| 5 | 27.584 | 3.464 | 1.497 / 81.6 | element 3 |
| 6 | 72.574 | 0.2 | air |  |
| 7 | 15.101 | 5.6 | 1.497 / 81.6 | element 4 |
| 8 | 43.146 | 0.66 | air |  |
| 9 | 17.391 | 1 | 1.7859 / 44.2 | element 5 |
| 10 | 9.425 | 4.164 | air |  |
| 11 | 11.284 | 4.745 | 1.6516 / 58.5 | element 6 |
| 12 | 127.77 | 2 | air |  |
| 13 | 895.554 | 2.8 | 1.83481 / 42.7 | element 7 |
| 14 | -11.414 | 0.8 | 1.744 / 44.8 | element 8 |
| 15 | 7.719 | 3.606 | air |  |
| 16 | infinity | 1.516 | air | stop |
| 17 | -491.963 | 0.8 | 1.804 / 46.6 | element 9 |
| 18 | 12.328 | 2.216 | 1.697 / 48.5 | element 10 |
| 19 | -17.514 | 7.5 | air |  |
| 20 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 21 | infinity | 2.606184 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.72 | mm | 0.179 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.61 | mm | 0.0224 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.1 deg | 5 | mm | 0.1 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
