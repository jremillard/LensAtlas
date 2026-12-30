# Camera lens, 9 elements, 100 mm, f/2.06

- lens: US4792219A/embodiment-2
- source: US4792219A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.06
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture long focus macro lens
system". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/2.06, with
a half field of 13.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.0681 | 7.7252 | 1.6968 / 55.52 | element 1 |
| 2 | 1276.2425 | 0.1769 | air |  |
| 3 | 39.9136 | 14.0998 | 1.72916 / 54.68 | element 2 |
| 4 | 65.1451 | 1.1111 | air |  |
| 5 | 108.4302 | 3.8815 | 1.7552 / 27.51 | element 3 |
| 6 | 26.3936 | 8.8889 | air |  |
| 7 | infinity | 6.6667 | air | stop |
| 8 | -41.9502 | 2.1258 | 1.59551 / 39.21 | element 4 |
| 9 | -304.7574 | 1.6111 | air |  |
| 10 | -140.852 | 5.3857 | 1.7725 / 49.66 | element 5 |
| 11 | -73.594 | 0.1667 | air |  |
| 12 | 105.0968 | 4.4445 | 1.7725 / 49.66 | element 6 |
| 13 | -110.1061 | 0.9515 | air |  |
| 14 | -501.3638 | 1.9858 | 1.51633 / 64.15 | element 7 |
| 15 | 53.7064 | 2.8756 | air |  |
| 16 | 127.671 | 3.3333 | 1.6727 / 32.1 | element 8 |
| 17 | 85.6474 | 2.8667 | air |  |
| 18 | 74.4577 | 9.447 | 1.6516 / 58.52 | element 9 |
| 19 | -129.1349 | 43.872184 | air | to the image |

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
