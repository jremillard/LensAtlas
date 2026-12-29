# Zoom lens, 5 elements, 9 to 18.03 mm, f/2.8

- lens: US4999007A/embodiment-7
- source: US4999007A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 18.03
- f_number: 2.8
- half_field_deg: 25 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 5 elements
with spherical surfaces only. The focal length is 9 to 18.03 mm at f/2.8, with a half field of 25 to
12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d5 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 33.629 | 1.497 | 6.813 | 13.525874 |
| 2 | 13.5 | 2.8 | 25 | 13.948 | 7.644 | 4.985 | 15.353677 |
| 3 | 18.03 | 2.8 | 12.5 | 2.334 | 14.712 | 2.65 | 17.688559 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.4524 | 1 | 1.6968 / 56.49 | element 1 |
| 2 | 15.857 | d2 | air |  |
| 3 | 27.9744 | 2.2977 | 1.72916 / 54.68 | element 2 |
| 4 | -254.0406 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 19.3522 | 1.5 | 1.7725 / 49.66 | element 3 |
| 7 | -20.0595 | 0.8 | air |  |
| 8 | -10.019 | 1 | 1.7847 / 26.3 | element 4 |
| 9 | 16.9956 | 1.0024 | air |  |
| 10 | 53.6906 | 2.069 | 1.8044 / 39.58 | element 5 |
| 11 | -10.4714 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 18.03 | mm | 0.0721 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
