# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US4443070A/embodiment-4
- source: US4443070A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Col, Ltd. from the patent "Camera lens system with long back focal distance
and large aperture ratio". It has 7 elements with spherical surfaces only. The focal length is 100
mm at f/1.4, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 14.07 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.414 | 9.76 | 1.744 / 44.87 | element 1 |
| 2 | 749.101 | 0.79 | air |  |
| 3 | 49.938 | 8.44 | 1.7725 / 49.62 | element 2 |
| 4 | 83.723 | 4.08 | air |  |
| 5 | 128.501 | 4.68 | 1.68893 / 31.16 | element 3 |
| 6 | 33.813 | 28.14 | air |  |
| 7 | -34.628 | 2.38 | 1.7552 / 27.53 | element 4 |
| 8 | 193.313 | 13.83 | 1.8061 / 40.74 | element 5 |
| 9 | -61.123 | 0.2 | air |  |
| 10 | -164 | 7.43 | 1.8042 / 46.5 | element 6 |
| 11 | -62.441 | 0.19 | air |  |
| 12 | 321.131 | 6.33 | 1.744 / 44.87 | element 7 |
| 13 | -184.115 | 73.900278 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 73.9 | mm | 0.296 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
