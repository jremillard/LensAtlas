# Microscope objective, 12 elements, 4.739 mm, f/1.075

- lens: US12585099B2/table-4
- source: US12585099B2
- example: Table 4, TABLE-US-00004 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.739
- f_number: 1.075
- half_field_deg: 3.69
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Microscope objective
lens". It has 12 elements with spherical surfaces only. The focal length is 4.739 mm at f/1.07, with
a half field of 3.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11.654 behind surface 9, as printed in the patent. The patent counts it from the front of
  the first lens: 45.156 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -45.156 | air | printed place of the stop |
| 2 | -30.946 | 1.067 | 1.755 / 52.34 | 1 in the patent, element 1 |
| 3 | 4.705 | 0 | air | 2 in the patent |
| 4 | 4.705 | 2.406 | 1.9229 / 18.9 | 3 in the patent, element 2 |
| 5 | 6.768 | 19.319 | air | 4 in the patent |
| 6 | 47.658 | 9.624 | 1.5691 / 71.3 | 5 in the patent, element 3 |
| 7 | -18.522 | 0 | air | 6 in the patent |
| 8 | -18.522 | 1.086 | 1.713 / 53.83 | 7 in the patent, element 4 |
| 9 | 27.158 | 0 | air | 8 in the patent |
| 10 | 27.158 | 11.654 | 1.5503 / 75.5 | 9 in the patent, element 5 |
| 11 | -19.809 | 5.848 | air | 10 in the patent |
| 12 | 76.128 | 6.699 | 1.437 / 95.1 | 11 in the patent, element 6 |
| 13 | -21.59 | 0 | air | 12 in the patent |
| 14 | -21.59 | 1.369 | 1.7433 / 49.24 | 13 in the patent, element 7 |
| 15 | 48.985 | 0 | air | 14 in the patent |
| 16 | 48.985 | 7.632 | 1.437 / 95.1 | 15 in the patent, element 8 |
| 17 | -30.604 | 0.775 | air | 16 in the patent |
| 18 | 63.412 | 6.721 | 1.4378 / 94.52 | 17 in the patent, element 9 |
| 19 | -33.408 | 0 | air | 18 in the patent |
| 20 | -33.408 | 8.877 | 1.8348 / 42.73 | 19 in the patent, element 10 |
| 21 | -93.891 | 1.558 | air | 20 in the patent |
| 22 | 24.326 | 6.609 | 1.5928 / 68.62 | 21 in the patent, element 11 |
| 23 | 154.697 | 0.997 | air | 22 in the patent |
| 24 | 17.438 | 5.953 | 1.6921 / 54.54 | 23 in the patent, element 12 |
| 25 | 23.251 | 15.5 | air | 24 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.739 | mm | 0.019 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.341 | mm | 0.0427 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.727 | mm | 0.0858 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.744 | mm | 0.198 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.293 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 22.824 | mm | 0.183 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 39.308 | mm | 0.314 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -19.995 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 44.398 | mm | 0.355 | printed | TABLE-US-00004 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 51.057 | mm | 0.408 | printed | TABLE-US-00004 or the text next to it |
| f_element10 | focal length of element 10 in air |  | -66.569 | mm | 0.533 | printed | TABLE-US-00004 or the text next to it |
| f_element11 | focal length of element 11 in air |  | 47.789 | mm | 0.382 | printed | TABLE-US-00004 or the text next to it |
| f_element12 | focal length of element 12 in air |  | 71.032 | mm | 0.568 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.69 deg | 0.24 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Corrected on 2026-12-30: the stop is 11.654 behind surface 9; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 45.156 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent.
