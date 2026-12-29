# Camera lens, 9 elements, 55 mm, f/1.43

- lens: US5835286A/embodiment-2
- source: US5835286A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55
- f_number: 1.43
- half_field_deg: 29.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 9 elements with spherical surfaces only. The focal length is 55 mm at
f/1.43, with a half field of 29.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.529 | 5.5642 | 1.804 / 46.58 | element 1 |
| 2 | 166.0697 | 0.1 | air |  |
| 3 | 29.1493 | 5.5747 | 1.7865 / 50 | element 2 |
| 4 | 54.6427 | 1.2922 | air |  |
| 5 | 100.0344 | 1.9 | 1.68893 / 31.08 | element 3 |
| 6 | 19.905 | 1.9 | 1.7859 / 44.19 | element 4 |
| 7 | 19.7377 | 7.4732 | air |  |
| 8 | infinity | 4.2625 | air | stop |
| 9 | -38.0892 | 6.1567 | 1.70154 / 41.24 | element 5 |
| 10 | -17.2836 | 1.9 | 1.7495 / 35.27 | element 6 |
| 11 | -51.9093 | 0.1 | air |  |
| 12 | 36.0019 | 7.6754 | 1.497 / 81.61 | element 7 |
| 13 | -60.5726 | 7.3838 | air |  |
| 14 | 159.3934 | 9.1431 | 1.7725 / 49.6 | element 8 |
| 15 | -168.6921 | 11.6742 | air |  |
| 16 | -22.1595 | 1.9 | 1.51602 / 56.8 | element 9 |
| 17 | -86.6002 | 7.029619 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55 | mm | 0.22 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
