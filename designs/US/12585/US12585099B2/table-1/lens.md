# Microscope objective, 12 elements, 4.01 mm, f/0.909

- lens: US12585099B2/table-1
- source: US12585099B2
- example: Table 1, TABLE-US-00001 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 0.909
- half_field_deg: 3.44
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Microscope objective
lens". It has 12 elements with spherical surfaces only. The focal length is 4.01 mm at f/0.91, with
a half field of 3.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 12.25 behind surface 9, as printed in the patent. The patent counts it from the front of the
  first lens: 44.73 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.435 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -44.73 | air | printed place of the stop |
| 2 | -25.439 | 1.04 | 1.755 / 52.34 | 1 in the patent, element 1 |
| 3 | 4.81 | 0 | air | 2 in the patent |
| 4 | 4.81 | 2.72 | 1.9229 / 18.9 | 3 in the patent, element 2 |
| 5 | 6.69 | 19.5 | air | 4 in the patent |
| 6 | 49.28 | 8.22 | 1.5691 / 71.3 | 5 in the patent, element 3 |
| 7 | -17.21 | 0 | air | 6 in the patent |
| 8 | -17.21 | 1 | 1.713 / 53.83 | 7 in the patent, element 4 |
| 9 | 28.9 | 0 | air | 8 in the patent |
| 10 | 28.9 | 12.25 | 1.5503 / 75.5 | 9 in the patent, element 5 |
| 11 | -20.08 | 0.29 | air | 10 in the patent |
| 12 | 73.26 | 8.47 | 1.437 / 95.1 | 11 in the patent, element 6 |
| 13 | -27.716 | 0 | air | 12 in the patent |
| 14 | -27.716 | 1 | 1.7433 / 49.24 | 13 in the patent, element 7 |
| 15 | 28.9 | 0 | air | 14 in the patent |
| 16 | 28.9 | 6.92 | 1.437 / 95.1 | 15 in the patent, element 8 |
| 17 | -39.7 | 0.18 | air | 16 in the patent |
| 18 | 32.52 | 8.54 | 1.4378 / 94.52 | 17 in the patent, element 9 |
| 19 | -27.716 | 0 | air | 18 in the patent |
| 20 | -27.716 | 1.46 | 1.8348 / 42.73 | 19 in the patent, element 10 |
| 21 | -86.27 | 0.72 | air | 20 in the patent |
| 22 | 32.52 | 4.93 | 1.5928 / 68.62 | 21 in the patent, element 11 |
| 23 | 389.22 | 0.2 | air | 22 in the patent |
| 24 | 18.189 | 5.83 | 1.6921 / 54.54 | 23 in the patent, element 12 |
| 25 | 49.28 | 15.303 | air | 24 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.28 | mm | 0.0422 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.946 | mm | 0.0876 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 23.467 | mm | 0.188 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.993 | mm | 0.12 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 23.627 | mm | 0.189 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 47.219 | mm | 0.378 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -18.891 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 39.483 | mm | 0.316 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 35.72 | mm | 0.286 | printed | TABLE-US-00001 or the text next to it |
| f_element10 | focal length of element 10 in air |  | -49.477 | mm | 0.396 | printed | TABLE-US-00001 or the text next to it |
| f_element11 | focal length of element 11 in air |  | 59.551 | mm | 0.476 | printed | TABLE-US-00001 or the text next to it |
| f_element12 | focal length of element 12 in air |  | 38.688 | mm | 0.31 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.435 deg | 0.24 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Corrected on 2026-12-30: the stop is 12.25 behind surface 9; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 44.73 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent.
