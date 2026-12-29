# Zoom lens, 12 elements, 9.21 to 71.921 mm, f/2

- lens: US5870231A/embodiment-4
- source: US5870231A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.21 to 71.921
- f_number: 2
- half_field_deg: 24.91 to 3.12
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 9.21 to 71.921 mm at f/2, with a half field of 24.91 to
3.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 9.2105 | 2 | 24.91 | 1.5 | 35.271 | 5.4748 | 6.59565 |
| 2 | 25.3861 | 2 | 8.93 | 21.7937 | 14.9705 | 2.8561 | 9.218545 |
| 3 | 71.9205 | 2 | 3.125 | 35.271 | 1.5 | 7.0388 | 5.032033 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.3743 | 2 | 1.81264 / 25.43 | element 1 |
| 2 | 45.0025 | 7.4886 | 1.59446 / 68.3 | element 2 |
| 3 | -340.0089 | 0.1 | air |  |
| 4 | 40.8856 | 4.8883 | 1.49845 / 81.61 | element 3 |
| 5 | 120.1895 | d5 | air |  |
| 6 | 286.5521 | 1.2 | 1.57098 / 71.3 | element 4 |
| 7 | 13.0951 | 5.6711 | air |  |
| 8 | -20.6424 | 1.2 | 1.53316 / 62.44 | element 5 |
| 9 | 31.3233 | 0.15 | air |  |
| 10 | 24.233 | 2.4986 | 1.84281 / 21 | element 6 |
| 11 | 61.6418 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 29.3495 | 10.2289 | 1.85649 / 32.28 | element 7 |
| 14 | -73.85 | 3.4469 | air |  |
| 15 | -13.7871 | 1.5 | 1.73429 / 28.46 | element 8 |
| 16 | 45.484 | 0.3934 | air |  |
| 17 | 36.3656 | 5.1622 | 1.4572 / 90.31 | element 9 |
| 18 | -13.0126 | d18 | air |  |
| 19 | 95.1415 | 2.5 | 1.79025 / 50 | element 10 |
| 20 | -45.4224 | 1.7826 | air |  |
| 21 | -17.8303 | 1.5 | 1.84281 / 21 | element 11 |
| 22 | -23.3514 | 0.15 | air |  |
| 23 | 28.7447 | 12.5002 | 1.74435 / 52.68 | element 12 |
| 24 | 155.6295 | 2 | air |  |
| 25 | infinity | 5 | 1.51825 / 64.15 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.2105 | mm | 0.0368 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 25.3861 | mm | 0.102 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 71.9205 | mm | 0.288 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a second row for the space after surface 18, D3' = 5.3885, 2.2668 and 2.7842. It
  is for a close object, whose distance is not in the table.
- The patent prints D1 = 35.3710 for the longest focal length. This is a misprint for 35.2710: the
  sum of D1 and D2 is constant.
