# Camera lens, 7 elements, 35 mm, f/2.8

- lens: US5528428A/embodiment-7
- source: US5528428A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.8
- half_field_deg: 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Compact wide-angle objective lens". It has 7
elements with spherical surfaces only. The focal length is 35 mm at f/2.8, with a half field of 31.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.026 | 1.5 | 1.57501 / 41.6 | element 1 |
| 2 | 8.859 | 3.28 | air |  |
| 3 | 14.478 | 4.6 | 1.84042 / 43.3 | element 2 |
| 4 | -226.717 | 1 | 1.64831 / 33.8 | element 3 |
| 5 | 13.585 | 4 | air |  |
| 6 | 78.289 | 2.5 | 1.80411 / 46.4 | element 4 |
| 7 | -13.768 | 1 | 1.6727 / 32.2 | element 5 |
| 8 | 100 | 1.15 | air |  |
| 9 | -20.464 | 2.95 | 1.79668 / 45.4 | element 6 |
| 10 | -10.474 | 0.8 | air |  |
| 11 | -9.468 | 1.5 | 1.58267 / 46.5 | element 7 |
| 12 | -16.567 | 25.07 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the second and the third lens component.
