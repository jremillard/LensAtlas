# Camera lens, 7 elements, 3.272 mm

- lens: US10838169B2/embodiment-6
- source: US10838169B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.272
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 3.272 mm.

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
| 1 | infinity | -0.049 | air | stop |
| 2 | 2.123628672 | 0.345 | 1.544 / 56.09 | element 1 |
| 3 | -11.41489114 | 0.075 | air |  |
| 4 | 5.216279969 | 0.323 | 1.544 / 56.09 | element 2 |
| 5 | -7.729115831 | 0.069 | air |  |
| 6 | -4.540597489 | 0.2 | 1.661 / 20.39 | element 3 |
| 7 | 3.937524834 | 0.162 | air |  |
| 8 | 2.311555686 | 0.209 | 1.544 / 56.09 | element 4 |
| 9 | 2.393008907 | 0.213 | air |  |
| 10 | -2.363989366 | 0.2 | 1.661 / 20.39 | element 5 |
| 11 | -2.588767702 | 0.056 | air |  |
| 12 | 2.868569873 | 0.286 | 1.544 / 56.09 | element 6 |
| 13 | -8.254419277 | 0.255 | air |  |
| 14 | 1.348646849 | 0.339 | 1.544 / 56.09 | element 7 |
| 15 | 0.758063345 | 0.242 | air |  |
| 16 | infinity | 0.175 | 1.517 / 64.2 |  |
| 17 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2715 | mm | 0.0131 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.756 | mm | 0.046 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.133 | mm | 0.0251 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 65.305 | mm | 0.522 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -63.397 | mm | 0.507 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.936 | mm | 0.0315 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.979 | mm | 0.0318 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element3` (calculated -3.16066). The patent means something else, or the number was misread.
