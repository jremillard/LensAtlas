# Camera lens, 8 elements, 3.11 mm

- lens: US10627607B2/embodiment-6
- source: US10627607B2
- example: Embodiment 6, TABLE-US-00011 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 8 elements with spherical surfaces only. The focal length is
3.11 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.809 | 2.391 | 1.8042 / 46.5 | element 1 |
| 2 | 4.801 | 2.009 | air |  |
| 3 | -87.269 | 1.735 | 1.5441 / 56.09 | element 2 |
| 4 | 5.106 | 1.159 | air |  |
| 5 | 6.017 | 2.19 | 1.741 / 52.6 | element 3 |
| 6 | -11.426 | 1.251 | air |  |
| 7 | 3.226 | 1.528 | 1.5441 / 56.09 | element 4 |
| 8 | 8.088 | 0.13 | air |  |
| 9 | infinity | 0.107 | air | stop in the patent, stop |
| 10 | 7.733 | 0.728 | 1.5441 / 56.09 | element 5 |
| 11 | -2.576 | 0.05 | air |  |
| 12 | -2.68 | 0.348 | 1.65038 / 21.52 | element 6 |
| 13 | 57.409 | 0.306 | air |  |
| 14 | 10.337 | 1.27 | 1.5348 / 55.71 | element 7 |
| 15 | -3.876 | 0.064 | air |  |
| 16 | 8.472 | 0.696 | 1.5348 / 55.71 | element 8 |
| 17 | 1.748 | 0.4 | air |  |
| 18 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.565 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0124 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.89 | mm | 0.0791 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -25.67 | mm | 0.205 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.62 | mm | 0.045 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.88 | mm | 0.071 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.64 | mm | 0.0291 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.93 | mm | 0.0314 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.44 | mm | 0.0435 | printed | TABLE-US-00011 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -4.27 | mm | 0.0342 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 33.69 | mm | 0.135 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element2` (calculated -8.8073), `bf` (calculated 1.26225). The patent means something else, or
  the number was misread.
