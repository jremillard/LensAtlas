# Telephoto lens, 10 elements, 44.65 mm, f/1.8

- lens: US9158096B2/table-1
- source: US9158096B2
- example: Table 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.65
- f_number: 1.8
- half_field_deg: 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by RICOH IMAGING COMPANY, LTD. from the patent "Large-aperture telephoto lens
system". It has 10 elements with spherical surfaces only. The focal length is 44.65 mm at f/1.8,
with a half field of 6.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.745 | 2.667 | 1.48749 / 70.4 | element 1 |
| 2 | -354.036 | 0.2 | air |  |
| 3 | 28.549 | 4.34 | 1.497 / 81.6 | element 2 |
| 4 | 142.74 | 0.1 | air |  |
| 5 | 16.929 | 5.32 | 1.497 / 81.6 | element 3 |
| 6 | 84.29 | 2.267 | air |  |
| 7 | 96.687 | 1 | 1.6398 / 34.6 | element 4 |
| 8 | 12.245 | 2.846 | air |  |
| 9 | 15.672 | 0.8 | 1.83481 / 42.7 | element 5 |
| 10 | 8.858 | 3.767 | 1.7725 / 49.6 | element 6 |
| 11 | 40.68 | 3.443 | air |  |
| 12 | 508.805 | 2.174 | 1.834 / 37.3 | element 7 |
| 13 | -10.478 | 0.8 | 1.8042 / 46.5 | element 8 |
| 14 | 11.136 | 3.634 | air |  |
| 15 | infinity | 3.901 | air | stop |
| 16 | 34.37 | 0.8 | 1.75211 / 25 | element 9 |
| 17 | 14.492 | 2.33 | 1.883 / 40.8 | element 10 |
| 18 | -40.717 | 7 | air |  |
| 19 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 20 | infinity | 2.351554 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.65 | mm | 0.179 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.35 | mm | 0.0223 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.3 deg | 5 | mm | 0.1 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
