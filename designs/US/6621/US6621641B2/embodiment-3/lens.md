# Camera lens, 9 elements, 16.66 mm, f/1.44

- lens: US6621641B2/embodiment-3
- source: US6621641B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.66
- f_number: 1.44
- half_field_deg: 18.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro-focus-type camera lens". It has
9 elements with spherical surfaces only. The focal length is 16.66 mm at f/1.44, with a half field
of 18.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.53 | 5.66 | 1.76376 / 43 | element 1 |
| 2 | 157.75 | 0.2 | air |  |
| 3 | 35.57 | 3.05 | 1.4744 / 69.6 | element 2 |
| 4 | 16.16 | 7.21 | air |  |
| 5 | -75.06 | 1.85 | 1.49001 / 80 | element 3 |
| 6 | 17.14 | 37.13 | air |  |
| 7 | infinity | 24.98 | air | stop |
| 8 | -802.4 | 5.3 | 1.50594 / 53.7 | element 4 |
| 9 | -41.86 | 0.2 | air |  |
| 10 | -352.77 | 2 | 1.84482 / 42.6 | element 5 |
| 11 | 40.75 | 7.7 | 1.497 / 81.5 | element 6 |
| 12 | -72.43 | 0.2 | air |  |
| 13 | 64.43 | 7.19 | 1.603 / 65.4 | element 7 |
| 14 | -48.21 | 2 | 1.84366 / 41.9 | element 8 |
| 15 | -113.44 | 0.2 | air |  |
| 16 | 34.81 | 6.1 | 1.43425 / 95 | element 9 |
| 17 | -150.86 | 0 | air |  |
| 18 | infinity | 33 | 1.60859 / 46.5 |  |
| 19 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 20 | infinity | 6.840203 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.66 | mm | 0.0666 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface with power |  | 53.04 | mm | 0.212 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
