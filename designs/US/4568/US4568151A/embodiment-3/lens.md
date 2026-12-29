# Camera lens, 5 elements, 10 mm, f/2.8

- lens: US4568151A/embodiment-3
- source: US4568151A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 5
elements with spherical surfaces only. The focal length is 10 mm at f/2.8, with a half field of 31.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1498 | 0.8187 | 1.72916 / 54.7 | element 1 |
| 2 | 7.762 | 0.2632 | air |  |
| 3 | -22.5988 | 0.2924 | 1.84666 / 23.9 | element 2 |
| 4 | 10.6345 | 0.4587 | air |  |
| 5 | infinity | 0.5438 | air | stop |
| 6 | 9.2066 | 0.2632 | 1.51742 / 52.4 | element 3 |
| 7 | 2.1659 | 0.9213 | 1.58875 / 51.2 | element 4 |
| 8 | -10.3153 | 1.5345 | air |  |
| 9 | -1.9663 | 0.2924 | 1.56873 / 63.1 | element 5 |
| 10 | -3.5151 | 4.494363 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
