# Camera lens, 7 elements, 100 mm, f/4.08

- lens: US5621575A/embodiment-5
- source: US5621575A
- example: Embodiment 5, in text.md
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
- Stop: 5.115 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.019 | 4.09 | 1.60183 / 49.75 | element 1 |
| 2 | 31.749 | 18.18 | air |  |
| 3 | 49.215 | 18.57 | 1.57441 / 57.57 | element 2 |
| 4 | -36.055 | 9.09 | 1.58258 / 50.33 | element 3 |
| 5 | 55.072 | 10.23 | air |  |
| 6 | 77.657 | 16.19 | 1.84979 / 41.91 | element 4 |
| 7 | -39.517 | 8.92 | 1.73751 / 31.89 | element 5 |
| 8 | 79.522 | 1.76 | air |  |
| 9 | 153.97 | 8.75 | 1.75192 / 47.97 | element 6 |
| 10 | -76.215 | 27.27 | air |  |
| 11 | -36.73 | 4.09 | 1.60231 / 42.53 | element 7 |
| 12 | -80.674 | 45.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the third and the fourth lens.
