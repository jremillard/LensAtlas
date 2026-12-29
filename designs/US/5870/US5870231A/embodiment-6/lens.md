# Zoom lens, 12 elements, 9.114 to 71.949 mm, f/2

- lens: US5870231A/embodiment-6
- source: US5870231A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.114 to 71.949
- f_number: 2
- half_field_deg: 24.86 to 3.13
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 9.114 to 71.949 mm at f/2, with a half field of 24.86
to 3.13 degrees. The table gives 3 positions.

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
| 1 | 9.1141 | 2 | 24.86 | 1.5 | 37.858 | 4.36 | 14.908355 |
| 2 | 25.4275 | 2 | 8.915 | 23.6392 | 15.7186 | 1.6631 | 17.606162 |
| 3 | 71.9494 | 2 | 3.13 | 37.858 | 1.5 | 5.7098 | 13.55708 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.967 | 2 | 1.81264 / 25.43 | element 1 |
| 2 | 48.7508 | 7.1493 | 1.57098 / 71.3 | element 2 |
| 3 | -499.7847 | 0.1 | air |  |
| 4 | 43.3093 | 4.9822 | 1.59446 / 68.3 | element 3 |
| 5 | 149.3725 | d5 | air |  |
| 6 | 417.8876 | 1.2 | 1.73234 / 54.68 | element 4 |
| 7 | 13.0492 | 5.137 | air |  |
| 8 | -24.5041 | 1.2 | 1.50558 / 62.81 | element 5 |
| 9 | 52.8681 | 0.15 | air |  |
| 10 | 25.8541 | 4.3158 | 1.84281 / 21 | element 6 |
| 11 | 80.7541 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 46.3648 | 10.3139 | 1.82017 / 46.62 | element 7 |
| 14 | -80.7457 | 6.6521 | air |  |
| 15 | -13.5421 | 1.5 | 1.59667 / 35.29 | element 8 |
| 16 | 60.8714 | 0.15 | air |  |
| 17 | 31.8959 | 8.033 | 1.49845 / 81.61 | element 9 |
| 18 | -18.0958 | d18 | air |  |
| 19 | 75.8589 | 2.5 | 1.57098 / 71.3 | element 10 |
| 20 | -47.3959 | 0.15 | air |  |
| 21 | 32.7892 | 2.5 | 1.57098 / 71.3 | element 11 |
| 22 | -65.0876 | 1.4258 | air |  |
| 23 | -23.7784 | 1.5 | 1.65258 / 31.23 | element 12 |
| 24 | -47.6853 | 2 | air |  |
| 25 | infinity | 5 | 1.51825 / 64.15 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1141 | mm | 0.0365 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 25.4275 | mm | 0.102 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 71.9494 | mm | 0.288 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a second row for the space after surface 18, D3' = 4.2768, 1.0759 and 1.5386. It
  is for a close object, whose distance is not in the table.
