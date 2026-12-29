# Camera lens, 7 elements, 100 mm, f/4.08

- lens: US5621575A/embodiment-1
- source: US5621575A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.08
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/4.08, with a half field of
38.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.04 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.122 | 4.03 | 1.63483 / 45.69 | element 1 |
| 2 | 30.256 | 15.46 | air |  |
| 3 | 41.637 | 15.18 | 1.66778 / 47.19 | element 2 |
| 4 | -72.103 | 7.84 | 1.68568 / 35.23 | element 3 |
| 5 | 70.6 | 10.08 | air |  |
| 6 | 88.729 | 22.1 | 1.805 / 47.5 | element 4 |
| 7 | -39.076 | 2.24 | 1.57064 / 41.75 | element 5 |
| 8 | 79.504 | 2.36 | air |  |
| 9 | 334.722 | 6.04 | 1.805 / 47.5 | element 6 |
| 10 | -110.474 | 15.6 | air |  |
| 11 | -28.656 | 4.03 | 1.805 / 24.75 | element 7 |
| 12 | -42.901 | 58.13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the third and the fourth lens.
