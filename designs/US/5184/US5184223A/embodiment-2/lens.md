# Zoom lens, 10 elements, 10.3 to 19.4 mm, f/2.8

- lens: US5184223A/embodiment-2
- source: US5184223A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 19.4
- f_number: 2.8
- half_field_deg: 22.2 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic imaging apparatus". It has 10
elements with spherical surfaces only. The focal length is 10.3 to 19.4 mm at f/2.8, with a half
field of 22.2 to 12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.8 | 22.2 | 1 | 0.8 | 9.738 | 11.780433 |
| 2 | 14.13 | 2.8 | not given | 5.651 | 1.2 | 4.687 | 11.780429 |
| 3 | 19.4 | 2.8 | 12.2 | 9.738 | 0.8 | 1 | 11.780493 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 29.0563 | 4 | air |  |
| 3 | 35.3314 | 2.3 | 1.72 / 50.25 | element 2 |
| 4 | -451.1343 | 0.15 | air |  |
| 5 | 24.7681 | 2.5 | 1.762 / 40.1 | element 3 |
| 6 | 254.5341 | d6 | air |  |
| 7 | 29.9207 | 0.9 | 1.6968 / 56.49 | element 4 |
| 8 | 8.3956 | 2 | air |  |
| 9 | -12.8964 | 0.8 | 1.617 / 62.79 | element 5 |
| 10 | 105.4936 | d10 | air |  |
| 11 | 31.0034 | 1.6 | 1.84666 / 23.78 | element 6 |
| 12 | -108.1124 | d12 | air |  |
| 13 | infinity | 1.8 | air | stop |
| 14 | 34.3689 | 2.1 | 1.7847 / 26.22 | element 7 |
| 15 | -13.9941 | 0.33 | air |  |
| 16 | -9.1439 | 4.8296 | 1.80518 / 25.43 | element 8 |
| 17 | 16.9225 | 3.6 | 1.58913 / 60.97 | element 9 |
| 18 | -10.8659 | 0.2 | air |  |
| 19 | 43.2673 | 2.1 | 1.60311 / 60.7 | element 10 |
| 20 | -28.1789 | 3 | air |  |
| 21 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 22 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 14.13 | mm | 0.0565 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
