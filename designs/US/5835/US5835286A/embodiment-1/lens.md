# Camera lens, 8 elements, 54.999 mm, f/1.43

- lens: US5835286A/embodiment-1
- source: US5835286A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 54.999
- f_number: 1.43
- half_field_deg: 29.5
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 8 elements with spherical surfaces only. The focal length is 54.999 mm at
f/1.43, with a half field of 29.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.76 | 5.447 | 1.804 / 46.58 | element 1 |
| 2 | 121.9316 | 0.1 | air |  |
| 3 | 29.3923 | 5.7784 | 1.741 / 52.65 | element 2 |
| 4 | 58.6074 | 1.3992 | air |  |
| 5 | 129.0872 | 2.7831 | 1.68893 / 31.08 | element 3 |
| 6 | 20.7811 | 7.0996 | air |  |
| 7 | infinity | 5.2572 | air | stop |
| 8 | -29.0337 | 2 | 1.60323 / 42.32 | element 4 |
| 9 | -174.2021 | 4.2529 | 1.6968 / 55.53 | element 5 |
| 10 | -39.7244 | 0.1546 | air |  |
| 11 | 34.775 | 7.5774 | 1.497 / 81.61 | element 6 |
| 12 | -71.6423 | 5.5579 | air |  |
| 13 | 119.0206 | 11.6665 | 1.497 / 81.61 | element 7 |
| 14 | -184.8317 | 12.9261 | air |  |
| 15 | -21.3238 | 2 | 1.56883 / 56.34 | element 8 |
| 16 | -57.5286 | 7.023446 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.999 | mm | 0.22 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
