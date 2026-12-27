# Camera lens, 5 elements, 4.24 mm

- lens: US8982478B2/example-4
- source: US8982478B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 5 elements with spherical surfaces only. The focal length is 4.24 mm.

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
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.6456 | 0.728 | 1.54488 / 54.87 | element 1 |
| 3 | 48.0664 | 0.102 | air |  |
| 4 | 76.001 | 0.361 | 1.63351 / 23.63 | element 2 |
| 5 | 3.4441 | 0.311 | air |  |
| 6 | 3.0909 | 0.31 | 1.53391 / 55.89 | element 3 |
| 7 | 4.1472 | 0.494 | air |  |
| 8 | -3.0817 | 0.382 | 1.63351 / 23.63 | element 4 |
| 9 | -4.414 | 0.132 | air |  |
| 10 | 1.1737 | 0.499 | 1.53391 / 55.89 | element 5 |
| 11 | 1.0455 | 0.543 | air |  |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.594 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.35 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.3439). The patent means something else, or the number was misread.
