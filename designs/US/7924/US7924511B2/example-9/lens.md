# Camera lens, 9 elements, 85 mm, f/1.45

- lens: US7924511B2/example-9
- source: US7924511B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.45
- half_field_deg: 14.38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, method for focusing, and imaging
apparatus equipped therewith". It has 9 elements with spherical surfaces only. The focal length is
85 mm at f/1.45, with a half field of 14.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.1219 | 11.2 | 1.603 / 65.47 | element 1 |
| 2 | 383.8573 | 0.1 | air |  |
| 3 | 43.0298 | 7.6 | 1.804 / 46.58 | element 2 |
| 4 | 65.1701 | 4.19 | air |  |
| 5 | 168.3702 | 2.3 | 1.6727 / 32.11 | element 3 |
| 6 | 28.3841 | 10.7 | air |  |
| 7 | infinity | 14.76993 | air | stop |
| 8 | 51.6258 | 3.6 | 1.795 / 45.3 | element 4 |
| 9 | -11753.424 | 3.3 | air |  |
| 10 | -52.1126 | 1.5 | 1.60342 / 38 | element 5 |
| 11 | 49.5651 | 6 | air |  |
| 12 | -41.8483 | 1.4 | 1.64769 / 33.79 | element 6 |
| 13 | 62.8163 | 7.3 | 1.8061 / 40.94 | element 7 |
| 14 | -40.3613 | 0.1 | air |  |
| 15 | 92.9455 | 3.4 | 1.6516 / 58.54 | element 8 |
| 16 | -164.6403 | 2.60043 | air |  |
| 17 | 306.5836 | 2 | 1.7725 / 49.61 | element 9 |
| 18 | 819.5894 | 38.110085 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.12 | mm | 0.152 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.38 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
