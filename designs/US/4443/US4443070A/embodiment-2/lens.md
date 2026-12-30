# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US4443070A/embodiment-2
- source: US4443070A
- example: Embodiment 2, in text.md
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
- Stop: 14.77 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.872 | 8.24 | 1.7725 / 49.62 | element 1 |
| 2 | 628.489 | 0.23 | air |  |
| 3 | 48.086 | 8.65 | 1.744 / 44.87 | element 2 |
| 4 | 81.938 | 4.95 | air |  |
| 5 | 114.699 | 3.88 | 1.68893 / 31.16 | element 3 |
| 6 | 32.911 | 29.54 | air |  |
| 7 | -33.157 | 2.33 | 1.74077 / 27.76 | element 4 |
| 8 | 277.242 | 12.47 | 1.8061 / 40.74 | element 5 |
| 9 | -56.432 | 0.23 | air |  |
| 10 | -137.843 | 7.62 | 1.8042 / 46.5 | element 6 |
| 11 | -58.269 | 0.19 | air |  |
| 12 | 269.964 | 6.05 | 1.72 / 50.34 | element 7 |
| 13 | -221.116 | 73.78504 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 73.79 | mm | 0.295 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
