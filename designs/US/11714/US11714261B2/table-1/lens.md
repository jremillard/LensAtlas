# Camera lens, 6 elements, 1.42 mm

- lens: US11714261B2/table-1
- source: US11714261B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.42
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly". It
has 6 elements with spherical surfaces only. The focal length is 1.42 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.19879 | 0.72 | 1.883 / 40.87 | element 1 |
| 2 | 3.021962 | 2.400482 | air |  |
| 3 | infinity | 1.063756 | 1.487 / 70.24 | element 2 |
| 4 | 2.08379 | 0.7011686 | air |  |
| 5 | 5.148399 | 1.496958 | 1.946 / 17.94 | element 3 |
| 6 | -13.96172 | 0.4251655 | air |  |
| 7 | infinity | 0.8392904 | air | stop |
| 8 | -26.02052 | 0.4025145 | 1.946 / 17.94 | element 4 |
| 9 | 2.879253 | 1.5 | 1.729 / 54.67 | element 5 |
| 10 | -3.540116 | 0.1000098 | air |  |
| 11 | 5.193744 | 1.339823 | 1.804 / 46.59 | element 6 |
| 12 | -21.5777 | 0.3 | air |  |
| 13 | infinity | 0.71 | 1.517 / 64.17 |  |
| 14 | infinity | 2.30227 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.42 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.570986 | mm | 0.0366 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.263378 | mm | 0.0341 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.09385 | mm | 0.0328 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.695208 | mm | 0.0216 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.408096 | mm | 0.0193 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.30492 | mm | 0.0424 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 3.31 | mm | 0.0132 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element3` (calculated 4.1335), `f_element4` (calculated -2.72195), `bf` (calculated 3.33628).
  The patent means something else, or the number was misread.
