# Zoom lens, 13 elements, 38.8 mm, f/4

- lens: US5666229A/embodiment-29
- source: US5666229A
- example: Embodiment 29, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.8
- f_number: 4
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 13
elements with spherical surfaces only. The focal length is 38.8 mm at f/4, with a half field of 30.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.3695 | 1.38 | 1.86074 / 23.01 | element 1 |
| 2 | 45.787 | 4.4 | 1.5186 / 69.98 | element 2 |
| 3 | -60.9915 | 2.2273 | air |  |
| 4 | -43.7761 | 1.26 | 1.80411 / 46.54 | element 3 |
| 5 | 19.8936 | 0.88 | air |  |
| 6 | 20.8266 | 2.76 | 1.78472 / 25.8 | element 4 |
| 7 | -242.4147 | 1.13 | air |  |
| 8 | -27.4354 | 1.26 | 1.7481 / 52.3 | element 5 |
| 9 | -166.9688 | 10.8513 | air |  |
| 10 | 46.891 | 1.88 | 1.58913 / 61.09 | element 6 |
| 11 | -69.748 | 0.13 | air |  |
| 12 | 20.6174 | 2.51 | 1.58913 / 61.09 | element 7 |
| 13 | -59.5192 | 1.26 | 1.79504 / 28.56 | element 8 |
| 14 | 436.9679 | 3.7674 | air |  |
| 15 | infinity | 1.88 | air | stop |
| 16 | 53.8202 | 2.51 | 1.51835 / 60.23 | element 9 |
| 17 | -16.8025 | 1.26 | 1.80518 / 25.35 | element 10 |
| 18 | -44.6622 | 7.5349 | air |  |
| 19 | -83.6953 | 2.89 | 1.80518 / 25.35 | element 11 |
| 20 | -18.0993 | 1.26 | 1.84042 / 45.35 | element 12 |
| 21 | -81.1007 | 4.63 | air |  |
| 22 | -11.1111 | 1.51 | 1.77279 / 49.45 | element 13 |
| 23 | -24.8181 | 16.144053 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.8 | mm | 0.155 | printed | lens table of Embodiment 29 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.1663 | mm | 0.0647 | printed | lens table of Embodiment 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 9, 14, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
