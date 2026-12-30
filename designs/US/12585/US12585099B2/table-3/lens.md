# Microscope objective, 12 elements, 6.57 mm, f/1.119

- lens: US12585099B2/table-3
- source: US12585099B2
- example: Table 3, TABLE-US-00003 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.57
- f_number: 1.119
- half_field_deg: 2.09
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Microscope objective
lens". It has 12 elements with spherical surfaces only. The focal length is 6.57 mm at f/1.12, with
a half field of 2.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11.429 behind surface 9, as printed in the patent. The patent counts it from the front of
  the first lens: 53.475 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -53.475 | air | printed place of the stop |
| 2 | 105.919 | 1 | 1.755 / 52.34 | 1 in the patent, element 1 |
| 3 | 8.942 | 0 | air | 2 in the patent |
| 4 | 8.942 | 13.561 | 1.9229 / 18.9 | 3 in the patent, element 2 |
| 5 | 7.397 | 20.855 | air | 4 in the patent |
| 6 | 48.946 | 5.585 | 1.5691 / 71.3 | 5 in the patent, element 3 |
| 7 | -20.204 | 0 | air | 6 in the patent |
| 8 | -20.204 | 1.045 | 1.713 / 53.83 | 7 in the patent, element 4 |
| 9 | 23.619 | 0 | air | 8 in the patent |
| 10 | 23.619 | 11.429 | 1.5503 / 75.5 | 9 in the patent, element 5 |
| 11 | -19.013 | 2.879 | air | 10 in the patent |
| 12 | 111.823 | 7.379 | 1.437 / 95.1 | 11 in the patent, element 6 |
| 13 | -42.672 | 0 | air | 12 in the patent |
| 14 | -42.672 | 1.017 | 1.7433 / 49.24 | 13 in the patent, element 7 |
| 15 | 21.831 | 0 | air | 14 in the patent |
| 16 | 21.831 | 4.069 | 1.437 / 95.1 | 15 in the patent, element 8 |
| 17 | -41.007 | 26.733 | air | 16 in the patent |
| 18 | 29.26 | 5.812 | 1.4378 / 94.52 | 17 in the patent, element 9 |
| 19 | -29.294 | 0 | air | 18 in the patent |
| 20 | -29.294 | 7.233 | 1.8348 / 42.73 | 19 in the patent, element 10 |
| 21 | -76.699 | 6.953 | air | 20 in the patent |
| 22 | 40.292 | 2.433 | 1.5928 / 68.62 | 21 in the patent, element 11 |
| 23 | 600.375 | 0.2 | air | 22 in the patent |
| 24 | 18.576 | 5.64 | 1.6921 / 54.54 | 23 in the patent, element 12 |
| 25 | 48.665 | 15.216 | air | 24 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.57 | mm | 0.0263 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.994 | mm | 0.104 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.442 | mm | 0.116 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 25.889 | mm | 0.207 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.123 | mm | 0.121 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 21.154 | mm | 0.169 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 71.719 | mm | 0.574 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -19.3 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 33.255 | mm | 0.266 | printed | TABLE-US-00003 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 34.478 | mm | 0.276 | printed | TABLE-US-00003 or the text next to it |
| f_element10 | focal length of element 10 in air |  | -61.01 | mm | 0.488 | printed | TABLE-US-00003 or the text next to it |
| f_element11 | focal length of element 11 in air |  | 72.738 | mm | 0.582 | printed | TABLE-US-00003 or the text next to it |
| f_element12 | focal length of element 12 in air |  | 40.317 | mm | 0.323 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.09 deg | 0.24 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- The printed field of view of 3.34° would give an image height of 0.19 mm, not the printed 0.240
  mm; the half field used here is the one that reaches 0.240 mm.
- Corrected on 2026-12-30: the stop is 11.429 behind surface 9; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 53.475 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent.
