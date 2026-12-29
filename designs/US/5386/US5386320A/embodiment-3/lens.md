# Zoom lens, 13 elements, 18.1 to 35 mm, f/2.8 to 3.5

- lens: US5386320A/embodiment-3
- source: US5386320A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.1 to 35
- f_number: 2.8 to 3.5
- half_field_deg: 51.15 to 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 18.1 to 35 mm at f/2.8 to 3.5, with a
half field of 51.15 to 32.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d26 |
|---|---|---|---|---|---|---|
| 1 | 18.1 | 2.8 | 51.15 | 2.506 | 23.034 | 36.876226 |
| 2 | 25.1 | 3.1 | 41.6 | 4.935 | 9.38 | 46.310783 |
| 3 | 35 | 3.5 | 32.2 | 1.5 | 3.607 | 58.251354 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.0056 | 4.7561 | 1.83481 / 42.72 | element 1 |
| 2 | 175.9624 | 0.1 | air |  |
| 3 | 38.3566 | 1.7 | 1.7865 / 50 | element 2 |
| 4 | 20.9081 | 7.6423 | air |  |
| 5 | 39.3769 | 1.7 | 1.883 / 40.78 | element 3 |
| 6 | 20.4097 | 2.4594 | air |  |
| 7 | 26.3856 | 2.1099 | 1.56883 / 56.34 | element 4 |
| 8 | 26.2092 | d8 | air |  |
| 9 | 37.1111 | 1.7 | 1.6968 / 56.49 | element 5 |
| 10 | 22.0713 | 3.5133 | air |  |
| 11 | 453.9855 | 1.7 | 1.72916 / 54.68 | element 6 |
| 12 | 41.3121 | 1.9821 | air |  |
| 13 | 27.0662 | 2.9122 | 1.72151 / 29.24 | element 7 |
| 14 | 104.578 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 160.94 | 2.6725 | 1.651 / 56.15 | element 8 |
| 17 | -53.9781 | 0.1 | air |  |
| 18 | 22.7165 | 8.7735 | 1.57444 / 56.47 | element 9 |
| 19 | -72.5208 | 1.4304 | air |  |
| 20 | -34.7058 | 7.5001 | 1.874 / 35.26 | element 10 |
| 21 | 30.1152 | 1.5034 | air |  |
| 22 | infinity | 3.0262 | 1.56907 / 71.3 | element 11 |
| 23 | -25.3684 | 0.1 | air |  |
| 24 | 523.0739 | 5.102 | 1.617 / 62.79 | element 12 |
| 25 | -17.4575 | 1.2 | 1.834 / 37.16 | element 13 |
| 26 | -29.9669 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.1 | mm | 0.0724 | printed | lens table of Embodiment 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 51.15 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 25.1 | mm | 0.1 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
