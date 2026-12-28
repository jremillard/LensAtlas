# Camera lens, 11 elements, 34.983 mm, f/1.8

- lens: US10061102B2/example-3
- source: US10061102B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.983
- f_number: 1.8
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 34.983 mm at f/1.8, with a half field
of 13.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.87887 | 4.708 | 1.72916 / 54.68 | element 1 |
| 2 | -189.08193 | 4.27 | air |  |
| 3 | 1216.27724 | 0.75 | 1.80518 / 25.42 | element 2 |
| 4 | 18.2688 | 2.496 | air |  |
| 5 | 51.00407 | 1.846 | 1.95906 / 17.47 | element 3 |
| 6 | 127.96618 | 0.1 | air |  |
| 7 | 16.32202 | 5.081 | 1.95906 / 17.47 | element 4 |
| 8 | 16.63075 | 5.447 | air |  |
| 9 | -15.72113 | 0.75 | 1.95906 / 17.47 | element 5 |
| 10 | 285.65226 | 2.393 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | -174.50241 | 6.212 | 1.6516 / 58.55 | element 6 |
| 13 | -25.93156 | 0.1 | air |  |
| 14 | -67.85766 | 3.724 | 1.95906 / 17.47 | element 7 |
| 15 | -26.57797 | 6.585 | air |  |
| 16 | 30.11319 | 7.556 | 1.497 / 81.61 | element 8 |
| 17 | -33.32285 | 0.75 | 1.80518 / 25.42 | element 9 |
| 18 | -111.04746 | 19.996 | air |  |
| 19 | 33.34834 | 3.253 | 1.84666 / 23.78 | element 10 |
| 20 | 14.34535 | 6.033 | 1.497 / 81.54 | element 11 |
| 21 | -314.35935 | 2 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.14 |  |
| 23 | infinity | 13.72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.983 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
