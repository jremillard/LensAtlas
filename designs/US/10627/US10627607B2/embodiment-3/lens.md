# Camera lens, 8 elements, 2.18 mm

- lens: US10627607B2/embodiment-3
- source: US10627607B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 8 elements with spherical surfaces only. The focal length is
2.18 mm.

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
| 1 | 261.414 | 1.066 | 1.5441 / 56.09 | element 1 |
| 2 | 4.284 | 3.564 | air |  |
| 3 | -6.99 | 2.516 | 1.65038 / 21.52 | element 2 |
| 4 | -59.583 | 0.1 | air |  |
| 5 | -64.298 | 1.47 | 1.68893 / 31.16 | element 3 |
| 6 | -6.79 | 0.1 | air |  |
| 7 | 2.495 | 1.494 | 1.5441 / 56.09 | element 4 |
| 8 | 19.508 | 0.49 | air |  |
| 9 | infinity | 0.359 | air | stop in the patent, stop |
| 10 | 10.557 | 0.975 | 1.5441 / 56.09 | element 5 |
| 11 | -2.146 | 0.028 | air |  |
| 12 | -1.983 | 0.431 | 1.65038 / 21.52 | element 6 |
| 13 | 14.221 | 0.114 | air |  |
| 14 | 5.441 | 0.896 | 1.5348 / 55.71 | element 7 |
| 15 | -3.595 | 0.09 | air |  |
| 16 | 3.419 | 0.58 | 1.5348 / 55.71 | element 8 |
| 17 | 1.473 | 0.38 | air |  |
| 18 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.524 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.98 | mm | 0.0638 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.82 | mm | 0.0866 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.08 | mm | 0.0406 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.35 | mm | 0.0268 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.62 | mm | 0.021 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.18 | mm | 0.0334 | printed | TABLE-US-00005 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.38 | mm | 0.043 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element6` (calculated -2.6481). The patent means something else, or the number was misread.
