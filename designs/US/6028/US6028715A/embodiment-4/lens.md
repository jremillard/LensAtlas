# Zoom lens, 16 elements, 97 to 41 mm, f/3

- lens: US6028715A/embodiment-4
- source: US6028715A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 97 to 41
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Variable magnification optical system". It has 16
elements with spherical surfaces only. The focal length is 97 to 41 mm at f/3. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 97 | 3 | not given | 48.053 | 5 | 3.5 | 10.202052 |
| 2 | 60.5 | 3 | not given | 24.111 | 33.05 | 9.392 | 10.201966 |
| 3 | 41 | 3 | not given | 1 | 65.188 | 10.365 | 10.201832 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 307.976 | 4.5 | 1.80518 / 25.46 | element 1 |
| 2 | 123.281 | 8.8 | 1.62041 / 60.34 | element 2 |
| 3 | -859.247 | 0.3 | air |  |
| 4 | 106.105 | 6.5 | 1.62041 / 60.34 | element 3 |
| 5 | 505.623 | d5 | air |  |
| 6 | 174.902 | 3.5 | 1.497 / 81.61 | element 4 |
| 7 | 38.299 | 15.5 | air |  |
| 8 | -148.257 | 2.5 | 1.497 / 81.61 | element 5 |
| 9 | 77.144 | 0.3 | air |  |
| 10 | 62.452 | 5 | 1.74 / 31.72 | element 6 |
| 11 | 156.006 | d11 | air |  |
| 12 | -50.652 | 1.5 | 1.497 / 81.61 | element 7 |
| 13 | 40.554 | 3 | air |  |
| 14 | 45.905 | 3 | 1.7495 / 35.04 | element 8 |
| 15 | 103.038 | d15 | air |  |
| 16 | 121.291 | 3 | 1.6968 / 55.46 | element 9 |
| 17 | -106.671 | 0.3 | air |  |
| 18 | infinity | 0.3 | air | stop |
| 19 | 45.893 | 5.2 | 1.62041 / 60.34 | element 10 |
| 20 | -62.585 | 1.5 | 1.70154 / 41.15 | element 11 |
| 21 | 108.002 | 1.8 | air |  |
| 22 | 274.767 | 1.7 | 1.5168 / 64.2 | element 12 |
| 23 | 37.738 | 46 | air |  |
| 24 | 252.709 | 11 | 1.497 / 81.61 | element 13 |
| 25 | -39.366 | 1.5 | air |  |
| 26 | -38.598 | 2.8 | 1.7495 / 35.04 | element 14 |
| 27 | -95.968 | 0.3 | air |  |
| 28 | 770.879 | 6 | 1.497 / 81.61 | element 15 |
| 29 | -80.76 | 0.3 | air |  |
| 30 | 115.076 | 6 | 1.497 / 81.61 | element 16 |
| 31 | -273.497 | 5 | air |  |
| 32 | infinity | 102.5 | 1.5168 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 97 | mm | 0.388 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.2 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.2 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 41 | mm | 0.164 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.2 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
