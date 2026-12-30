# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4390250A/embodiment-5
- source: US4390250A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.285 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.013 | 8.49 | 1.757 / 47.87 | element 1 |
| 2 | 72.947 | 3.81 | air |  |
| 3 | -172.818 | 2.93 | 1.84666 / 23.9 | element 2 |
| 4 | 94.594 | 5.87 | air |  |
| 5 | 65.779 | 5.87 | 1.7432 / 49.31 | element 3 |
| 6 | -152.193 | 6.57 | air |  |
| 7 | -414.22 | 5.87 | 1.78472 / 25.71 | element 4 |
| 8 | -378.671 | 11.18 | air |  |
| 9 | -19.239 | 3.52 | 1.7495 / 35.27 | element 5 |
| 10 | -44.182 | 2.05 | air |  |
| 11 | -95.013 | 10.26 | 1.71736 / 29.51 | element 6 |
| 12 | -48.65 | 35.018752 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The F-number and the field are the one the patent names for the invention as a whole, not next to
  the table.
