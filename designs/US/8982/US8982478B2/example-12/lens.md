# Camera lens, 5 elements, 4.32 mm

- lens: US8982478B2/example-12
- source: US8982478B2
- example: Example 12, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 5 elements with spherical surfaces only. The focal length is 4.32 mm.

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
| 2 | 1.6323 | 0.755 | 1.54488 / 54.87 | element 1 |
| 3 | 33.7409 | 0.172 | air |  |
| 4 | -3.2035 | 0.302 | 1.63351 / 23.63 | element 2 |
| 5 | -15.155 | 0.281 | air |  |
| 6 | 11.8876 | 0.304 | 1.53391 / 55.89 | element 3 |
| 7 | -37.9375 | 0.528 | air |  |
| 8 | -2.7689 | 0.36 | 1.63351 / 23.63 | element 4 |
| 9 | -7.1426 | 0.122 | air |  |
| 10 | 1.0782 | 0.515 | 1.53391 / 55.89 | element 5 |
| 11 | 1.1023 | 0.543 | air |  |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.768 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.49 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
