# Microscope objective, 12 elements, 6.008 mm, f/2.009

- lens: US12585099B2/table-2
- source: US12585099B2
- example: Table 2, TABLE-US-00002 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.008
- f_number: 2.009
- half_field_deg: 2.31
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Microscope objective
lens". It has 12 elements with spherical surfaces only. The focal length is 6.008 mm at f/2.01, with
a half field of 2.31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.001 behind surface 11, as printed in the patent. The patent counts it from the front of
  the first lens: 41.127 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.315 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -41.127 | air | printed place of the stop |
| 2 | -1122.641 | 4.125 | 1.755 / 52.34 | 1 in the patent, element 1 |
| 3 | 5.017 | 0 | air | 2 in the patent |
| 4 | 5.017 | 1.008 | 1.9229 / 18.9 | 3 in the patent, element 2 |
| 5 | 7.567 | 27.273 | air | 4 in the patent |
| 6 | 44.391 | 1.808 | 1.5691 / 71.3 | 5 in the patent, element 3 |
| 7 | -38.067 | 0 | air | 6 in the patent |
| 8 | -38.067 | 1 | 1.713 / 53.83 | 7 in the patent, element 4 |
| 9 | 18.045 | 0 | air | 8 in the patent |
| 10 | 18.045 | 5.912 | 1.5503 / 75.5 | 9 in the patent, element 5 |
| 11 | -19.506 | 4.844 | air | 10 in the patent |
| 12 | 61.449 | 14 | 1.437 / 95.1 | 11 in the patent, element 6 |
| 13 | -32.584 | 0 | air | 12 in the patent |
| 14 | -32.584 | 5.469 | 1.7433 / 49.24 | 13 in the patent, element 7 |
| 15 | 24.331 | 0 | air | 14 in the patent |
| 16 | 24.331 | 2.907 | 1.437 / 95.1 | 15 in the patent, element 8 |
| 17 | -59.529 | 1.041 | air | 16 in the patent |
| 18 | 23.844 | 2.424 | 1.4378 / 94.52 | 17 in the patent, element 9 |
| 19 | -21.078 | 0 | air | 18 in the patent |
| 20 | -21.078 | 11 | 1.8348 / 42.73 | 19 in the patent, element 10 |
| 21 | -76.742 | 4.028 | air | 20 in the patent |
| 22 | 96.931 | 2.134 | 1.5928 / 68.62 | 21 in the patent, element 11 |
| 23 | -100.968 | 1.28 | air | 22 in the patent |
| 24 | 17.073 | 4.368 | 1.6921 / 54.54 | 23 in the patent, element 12 |
| 25 | 85.232 | 14.474 | air | 24 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.008 | mm | 0.024 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.605 | mm | 0.0528 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.559 | mm | 0.108 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 36.3 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.043 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.041 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 51.036 | mm | 0.408 | printed | TABLE-US-00002 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -18.003 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 39.945 | mm | 0.32 | printed | TABLE-US-00002 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 25.982 | mm | 0.208 | printed | TABLE-US-00002 or the text next to it |
| f_element10 | focal length of element 10 in air |  | -38.249 | mm | 0.306 | printed | TABLE-US-00002 or the text next to it |
| f_element11 | focal length of element 11 in air |  | 83.758 | mm | 0.67 | printed | TABLE-US-00002 or the text next to it |
| f_element12 | focal length of element 12 in air |  | 30.059 | mm | 0.24 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.315 deg | 0.24 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- Corrected on 2026-12-30: the stop is 0.001 behind surface 11; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 41.127 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent. At half to
  two thirds of the field the light spot is now 0.62 micrometers (rms radius); before, it was 15.
