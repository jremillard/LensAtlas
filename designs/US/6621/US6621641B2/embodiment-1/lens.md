# Camera lens, 9 elements, 15.71 mm, f/1.44

- lens: US6621641B2/embodiment-1
- source: US6621641B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.71
- f_number: 1.44
- half_field_deg: 19.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro-focus-type camera lens". It has
9 elements with spherical surfaces only. The focal length is 15.71 mm at f/1.44, with a half field
of 19.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.79 | 5.14 | 1.83356 / 35.1 | element 1 |
| 2 | 824.74 | 0.83 | air |  |
| 3 | 22.6 | 2.04 | 1.49506 / 65.1 | element 2 |
| 4 | 14.78 | 8.29 | air |  |
| 5 | -44.7 | 1.91 | 1.64664 / 59.2 | element 3 |
| 6 | 18.09 | 33.03 | air |  |
| 7 | infinity | 19.52 | air | stop |
| 8 | 69.68 | 6.35 | 1.57111 / 41.4 | element 4 |
| 9 | -50.52 | 0.45 | air |  |
| 10 | -12266.88 | 2.1 | 1.84481 / 42.6 | element 5 |
| 11 | 31.44 | 8.25 | 1.497 / 81.5 | element 6 |
| 12 | -71 | 0.27 | air |  |
| 13 | 106.73 | 8.27 | 1.603 / 65.4 | element 7 |
| 14 | -26.88 | 2.07 | 1.83741 / 42.1 | element 8 |
| 15 | -108.56 | 0.29 | air |  |
| 16 | 40.03 | 7.07 | 1.43425 / 95 | element 9 |
| 17 | -70.23 | 0 | air |  |
| 18 | infinity | 33 | 1.60859 / 46.5 |  |
| 19 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 20 | infinity | 8.572649 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.71 | mm | 0.0628 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface with power |  | 54.77 | mm | 0.219 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
