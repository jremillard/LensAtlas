# Camera lens, 7 elements, 4.884 mm

- lens: US10838169B2/embodiment-4
- source: US10838169B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.884
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 4.884 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.342 | air | stop |
| 2 | 2.383255572 | 1 | 1.544 / 56.09 | element 1 |
| 3 | 36.22945911 | 0.101 | air |  |
| 4 | -26.37799273 | 0.574 | 1.544 / 56.09 | element 2 |
| 5 | -3.626922672 | 0.03 | air |  |
| 6 | -2.983928227 | 0.324 | 1.661 / 20.39 | element 3 |
| 7 | 49.20064476 | 0.037 | air |  |
| 8 | 1.481005395 | 0.275 | 1.661 / 20.39 | element 4 |
| 9 | 1.355049998 | 0.385 | air |  |
| 10 | 2.517699339 | 0.275 | 1.661 / 20.39 | element 5 |
| 11 | 2.110227348 | 0.235 | air |  |
| 12 | 3.524964774 | 0.398 | 1.584 / 29.89 | element 6 |
| 13 | -683.8474211 | 0.587 | air |  |
| 14 | 2.186825419 | 0.503 | 1.544 / 56.09 | element 7 |
| 15 | 1.39022866 | 0.249 | air |  |
| 16 | infinity | 0.175 | 1.517 / 64.2 |  |
| 17 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8841 | mm | 0.0195 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.625 | mm | 0.037 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.636 | mm | 0.0611 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.209 | mm | 0.0337 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -188.787 | mm | 1.51 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -26.786 | mm | 0.214 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.971 | mm | 0.0478 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -8.999 | mm | 0.072 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element3` (calculated -4.24565), `f_element4` (calculated -183.8). The patent means something
  else, or the number was misread.
