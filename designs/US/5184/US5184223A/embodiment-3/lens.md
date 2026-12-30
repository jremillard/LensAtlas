# Zoom lens, 11 elements, 10.3 to 19.4 mm, f/2.8

- lens: US5184223A/embodiment-3
- source: US5184223A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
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

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic imaging apparatus". It has 11
elements with spherical surfaces only. The focal length is 10.3 to 19.4 mm at f/2.8, with a half
field of 22.2 to 12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.8 | 22.2 | 0.7 | 11.414 | 3.479 | 3 | 7.81362 |
| 2 | 14.13 | 2.8 | not given | 6.036 | 6.078 | 3.232 | 3.247 | 7.818075 |
| 3 | 19.4 | 2.8 | 12.2 | 11.114 | 1 | 3.45 | 3.029 | 7.822957 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 262.6357 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 32.1189 | 4 | air |  |
| 3 | 35.6036 | 1.9 | 1.72 / 50.25 | element 2 |
| 4 | 379.3918 | 0.15 | air |  |
| 5 | 29.0961 | 2.1 | 1.762 / 40.1 | element 3 |
| 6 | -87967.3801 | d6 | air |  |
| 7 | 21.8301 | 0.9 | 1.8348 / 37.16 | element 4 |
| 8 | 9.6697 | 1.92 | air |  |
| 9 | -13.4708 | 0.8 | 1.6223 / 53.2 | element 5 |
| 10 | 15.0561 | 2.1 | 1.80518 / 25.43 | element 6 |
| 11 | -47.9894 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | 23.1921 | 2.3 | 1.801 / 34.97 | element 7 |
| 14 | -11.6696 | 0.17 | air |  |
| 15 | -9.4168 | 0.8 | 1.74 / 28.29 | element 8 |
| 16 | -595.8074 | d16 | air |  |
| 17 | -147.3997 | 0.8 | 1.84666 / 23.78 | element 9 |
| 18 | 15.9896 | 0.11 | air |  |
| 19 | 18.3792 | 3.6 | 1.6968 / 55.52 | element 10 |
| 20 | -12.9613 | 0.2 | air |  |
| 21 | 87.411 | 1.9 | 1.6968 / 55.52 | element 11 |
| 22 | -47.4639 | d22 | air |  |
| 23 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 24 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 14.13 | mm | 0.0565 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
