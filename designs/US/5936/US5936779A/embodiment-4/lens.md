# Camera lens, 11 elements, 45.1 mm, f/2.8

- lens: US5936779A/embodiment-4
- source: US5936779A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45.1
- f_number: 2.8
- half_field_deg: 15.34
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Lens system". It has 11 elements with
spherical surfaces only. The focal length is 45.1 mm at f/2.8, with a half field of 15.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.335 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.4322 | 4.97 | 1.71615 / 53.84 | element 1 |
| 2 | -208.711 | 0.651 | air |  |
| 3 | 22.1251 | 3.355 | 1.48915 / 70.2 | element 2 |
| 4 | 14.6316 | 6.348 | air |  |
| 5 | -33.8819 | 2 | 1.67158 / 33.04 | element 3 |
| 6 | 37.0659 | 1.962 | air |  |
| 7 | -260.6315 | 6.548 | 1.48915 / 70.2 | element 4 |
| 8 | 26.8439 | 3.5 | 1.85504 / 23.78 | element 5 |
| 9 | -244.0879 | 2.01 | air |  |
| 10 | infinity | 3.443 | air | stop |
| 11 | -48.2322 | 5 | 1.48915 / 70.2 | element 6 |
| 12 | -15.8482 | 2.294 | 1.63004 / 35.7 | element 7 |
| 13 | -29.9018 | 15.654 | air |  |
| 14 | -76.5997 | 3.65 | 1.80642 / 34.97 | element 8 |
| 15 | 42.2078 | 6.907 | 1.48915 / 70.2 | element 9 |
| 16 | -43.2021 | 8.936 | air |  |
| 17 | 108.075 | 8.821 | 1.49845 / 81.61 | element 10 |
| 18 | -43.6766 | 2 | air |  |
| 19 | 76.2644 | 4 | 1.48915 / 70.2 | element 11 |
| 20 | 1917.4776 | 1.701 | air |  |
| 21 | infinity | 2 | 1.51825 / 64.15 |  |
| 22 | infinity | 2 | air |  |
| 23 | infinity | 18 | 1.51825 / 64.15 |  |
| 24 | infinity | 4 | air |  |
| 25 | infinity | 55 | 1.58566 / 46.33 |  |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 10 | 1.51825 / 64.15 |  |
| 28 | infinity | 1.240582 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.1 | mm | 0.18 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
