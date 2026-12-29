# Reproduction lens, 6 elements, 60.03 mm

- lens: US5920434A/table-5
- source: US5920434A
- example: Table 5, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.03
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Color-image-reading Gaussian
lens". It has 6 elements with spherical surfaces only. The focal length is 60.03 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.6 behind surface 5, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.806 | 4 | 1.57135 / 53 | element 1 |
| 2 | 113.58 | 0.3 | air |  |
| 3 | 19.671 | 4.91 | 1.56907 / 71.3 | element 2 |
| 4 | -48.07 | 1.5 | 1.6134 / 44.3 | element 3 |
| 5 | 11.634 | 9.2 | air |  |
| 6 | -12.146 | 1.5 | 1.6134 / 44.3 | element 4 |
| 7 | 30.011 | 4.86 | 1.56907 / 71.3 | element 5 |
| 8 | -21.477 | 1.57 | air |  |
| 9 | infinity | 3.8 | 1.6393 / 44.9 | element 6 |
| 10 | -26.328 | 37.590926 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.03 | mm | 0.24 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the third and the fourth lens.
