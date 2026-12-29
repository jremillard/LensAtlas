# Camera lens, 7 elements, 100 mm, f/4.08

- lens: US5621575A/embodiment-3
- source: US5621575A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.08
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/4.08, with a half field of
37.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.9 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.895 | 3.92 | 1.49804 / 55.37 | element 1 |
| 2 | 29.337 | 12.98 | air |  |
| 3 | 47.708 | 18.99 | 1.60135 / 61.1 | element 2 |
| 4 | -31.249 | 7.63 | 1.60101 / 54.17 | element 3 |
| 5 | 63.013 | 9.8 | air |  |
| 6 | 107.167 | 21.79 | 1.805 / 47.5 | element 4 |
| 7 | -33.105 | 2.32 | 1.64288 / 34.08 | element 5 |
| 8 | 103.925 | 2.24 | air |  |
| 9 | 889.052 | 8.44 | 1.80069 / 47.93 | element 6 |
| 10 | -53.996 | 9.83 | air |  |
| 11 | -34.361 | 3.92 | 1.52 / 51.25 | element 7 |
| 12 | -150.683 | 61.89 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the third and the fourth lens.
