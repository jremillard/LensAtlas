# Camera lens, 7 elements, 100 mm, f/4.08

- lens: US5621575A/embodiment-2
- source: US5621575A
- example: Embodiment 2, in text.md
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
| 1 | 55.486 | 4.09 | 1.6201 / 48.64 | element 1 |
| 2 | 31.245 | 17.62 | air |  |
| 3 | 50.979 | 12.81 | 1.805 / 39.09 | element 2 |
| 4 | -202.59 | 7.95 | 1.80387 / 24.81 | element 3 |
| 5 | 84.09 | 10.23 | air |  |
| 6 | 135.488 | 20.67 | 1.805 / 47.5 | element 4 |
| 7 | -39.788 | 7.95 | 1.55523 / 44.65 | element 5 |
| 8 | 131.528 | 2.89 | air |  |
| 9 | -319.581 | 7.39 | 1.805 / 47.5 | element 6 |
| 10 | -64.937 | 13.27 | air |  |
| 11 | -31.439 | 4.09 | 1.805 / 24.75 | element 7 |
| 12 | -51.739 | 61.57 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the third and the fourth lens.
