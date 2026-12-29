# Camera lens, 5 elements, 4.6 mm, f/2

- lens: US6075658A/embodiment-5
- source: US6075658A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 2
- half_field_deg: 28.7
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 5 elements with
spherical surfaces only. The focal length is 4.6 mm at f/2, with a half field of 28.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.267 | 0.7 | 1.59142 / 61 | element 1 |
| 2 | 3.5 | 0.4 | air |  |
| 3 | 9.33 | 2.1 | 1.83962 / 42.8 | element 2 |
| 4 | -5.804 | 1.1 | air |  |
| 5 | infinity | 1.7 | air | stop |
| 6 | -13.126 | 1.8 | 1.80831 / 46.3 | element 3 |
| 7 | -4.959 | 0.1 | air |  |
| 8 | 9.464 | 1 | 1.85504 / 23.6 | element 4 |
| 9 | 4.042 | 0.5 | air |  |
| 10 | 7.197 | 2.3 | 1.83962 / 42.8 | element 5 |
| 11 | -13.464 | 1.7 | air |  |
| 12 | infinity | 1.9 | 1.51825 / 63.8 |  |
| 13 | infinity | 0.071736 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
