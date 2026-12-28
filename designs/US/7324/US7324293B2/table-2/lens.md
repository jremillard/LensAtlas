# Camera lens, 8 elements, 20.6 mm, f/3.3

- lens: US7324293B2/table-2
- source: US7324293B2
- example: Table 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.6
- f_number: 3.3
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Wide-angle lens system". It has 8 elements with
spherical surfaces only. The focal length is 20.6 mm at f/3.3, with a half field of 35.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.251 | 2.76 | 1.5864 / 48.4 | element 1 |
| 2 | 97.504 | 0.1 | air |  |
| 3 | 15.993 | 1.2 | 1.77 / 49 | element 2 |
| 4 | 7.599 | 3.54 | air |  |
| 5 | 37.038 | 1.2 | 1.804 / 46.6 | element 3 |
| 6 | 9.052 | 3.04 | air |  |
| 7 | 15.781 | 4.25 | 1.75692 / 26.8 | element 4 |
| 8 | -64.512 | 2.59 | air |  |
| 9 | infinity | 0.99 | air | stop in the patent, stop |
| 10 | 172.756 | 2.51 | 1.54001 / 46.4 | 9 in the patent, element 5 |
| 11 | -11.089 | 1 | 1.807 / 28 | 10 in the patent, element 6 |
| 12 | 34.342 | 0.87 | air | 11 in the patent |
| 13 | -105.548 | 2.82 | 1.48749 / 70.2 | 12 in the patent, element 7 |
| 14 | -10.386 | 0.1 | air | 13 in the patent |
| 15 | -167.462 | 2.21 | 1.65 / 57.2 | 14 in the patent, element 8 |
| 16 | -18.013 | 37.80677 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.6 | mm | 0.0824 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.8 | mm | 0.151 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
