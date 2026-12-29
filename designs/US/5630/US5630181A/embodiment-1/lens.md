# Zoom lens, 11 elements, 39 to 153.983 mm, f/4.46 to 10.97

- lens: US5630181A/embodiment-1
- source: US5630181A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 153.983
- f_number: 4.46 to 10.97
- half_field_deg: 29.06 to 7.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 39 to 153.983 mm at f/4.46 to 10.97, with
a half field of 29.06 to 7.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.0002 | 4.46 | 29.06 | 2.1456 | 4.3122 | 2.6296 | 17.4446 | 7.922291 |
| 2 | 75.729 | 6.96 | 15.41 | 12.6969 | 2.4055 | 4.5363 | 9.9322 | 27.57531 |
| 3 | 153.9831 | 10.97 | 7.81 | 24.6132 | 1.8932 | 5.0486 | 2.3981 | 64.49396 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.0694 | 4.039 | 1.48749 / 70.45 | element 1 |
| 2 | -42.2262 | 1.388 | 1.86074 / 23.01 | element 2 |
| 3 | -68.7414 | d3 | air |  |
| 4 | -31.696 | 1.01 | 1.835 / 42.97 | element 3 |
| 5 | 22.2335 | 0.884 | air |  |
| 6 | 19.5737 | 2.903 | 1.80518 / 25.46 | element 4 |
| 7 | -62.2141 | 0.631 | air |  |
| 8 | -22.2485 | 1.01 | 1.835 / 43.97 | element 5 |
| 9 | -195.8156 | d9 | air |  |
| 10 | 1264.136 | 2.146 | 1.5168 / 64.1 | element 6 |
| 11 | -20.9008 | d11 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | 27.9508 | 4.418 | 1.5168 / 64.1 | element 7 |
| 14 | -11.9936 | 1.262 | 1.84666 / 23.83 | element 8 |
| 15 | -22.8355 | d15 | air |  |
| 16 | -48.8629 | 3.229 | 1.84666 / 23.83 | element 9 |
| 17 | -19.3572 | 1.239 | air |  |
| 18 | -23.4 | 1.262 | 1.8042 / 46.51 | element 10 |
| 19 | -78.0116 | 4.236 | air |  |
| 20 | -14.3676 | 1.515 | 1.8042 / 46.51 | element 11 |
| 21 | -72.2972 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0002 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 75.729 | mm | 0.303 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 153.9831 | mm | 0.616 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.9516 | mm | 0.0318 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.6471 | mm | 0.111 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.6725 | mm | 0.259 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
