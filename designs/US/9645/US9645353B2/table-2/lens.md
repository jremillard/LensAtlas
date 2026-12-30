# Camera lens, 13 elements, 85.383 mm, f/1.835

- lens: US9645353B2/table-2
- source: US9645353B2
- example: Table 2, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85.383
- f_number: 1.835
- half_field_deg: 14.313
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Tamron Co., Ltd. from the patent "Optical system and image pickup apparatus". It
has 13 elements with spherical surfaces only. The focal length is 85.383 mm at f/1.835.84, with a half
field of 14.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.313 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.9028 | 5.364 | 2.001 / 29.13 | element 1 |
| 2 | 566.6963 | 1.819 | air |  |
| 3 | 51.6297 | 6.718 | 1.437 / 95.1 | element 2 |
| 4 | -561.2666 | 1.5 | 1.834 / 37.34 | element 3 |
| 5 | 105.4748 | 3.174 | air |  |
| 6 | 1023.6021 | 1.5 | 1.54814 / 45.82 | element 4 |
| 7 | 37.8688 | 9.262 | air |  |
| 8 | 37.2843 | 4.583 | 1.881 / 40.14 | element 5 |
| 9 | 103 | 0.2 | air |  |
| 10 | 65.6202 | 1.3 | 1.7552 / 27.53 | element 6 |
| 11 | 24.3217 | 7.561 | 1.497 / 81.61 | element 7 |
| 12 | -1801.5179 | 1.483 | air |  |
| 13 | 344.5212 | 1.2 | 1.64769 / 33.84 | element 8 |
| 14 | 27.1594 | 5.972 | air |  |
| 15 | infinity | 1.2 | air | stop |
| 16 | 70.6898 | 3.128 | 1.83481 / 42.72 | element 9 |
| 17 | -210.3942 | 0.5 | air |  |
| 18 | -908.0358 | 1 | 1.83481 / 42.72 | element 10 |
| 19 | 71.4025 | 5.895 | air |  |
| 20 | -27.6685 | 1 | 1.72825 / 28.32 | element 11 |
| 21 | 73.2794 | 7.325 | 1.91082 / 35.25 | element 12 |
| 22 | -43.2675 | 0.2 | air |  |
| 23 | 1368.9942 | 5.495 | 2.001 / 29.13 | element 13 |
| 24 | -69.0631 | 45.502 | air |  |
| 25 | infinity | 2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.383 | mm | 0.342 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
