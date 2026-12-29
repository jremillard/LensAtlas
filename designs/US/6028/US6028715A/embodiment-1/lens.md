# Zoom lens, 16 elements, 97 to 41 mm, f/3

- lens: US6028715A/embodiment-1
- source: US6028715A
- example: Embodiment 1, in text.md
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
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 97 | 3 | not given | 59.683 | 3.354 | 2.975 | 8.710447 |
| 2 | 60.5 | 3 | not given | 30.111 | 31.685 | 4.216 | 8.710039 |
| 3 | 41 | 3 | not given | 0.836 | 62.203 | 2.974 | 8.710252 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 192.507 | 4 | 1.80518 / 25.46 | element 1 |
| 2 | 104.88 | 8.8 | 1.62041 / 60.34 | element 2 |
| 3 | infinity | 0.3 | air |  |
| 4 | 144.329 | 5 | 1.62041 / 60.34 | element 3 |
| 5 | 519.745 | d5 | air |  |
| 6 | 131.972 | 2.5 | 1.497 / 81.61 | element 4 |
| 7 | 30.724 | 15.5 | air |  |
| 8 | -107.557 | 2 | 1.497 / 81.61 | element 5 |
| 9 | 73.888 | 0.3 | air |  |
| 10 | 48.844 | 4 | 1.7495 / 35.04 | element 6 |
| 11 | 117.827 | d11 | air |  |
| 12 | -64.548 | 1.5 | 1.497 / 81.61 | element 7 |
| 13 | 43.004 | 3 | air |  |
| 14 | 45.905 | 3 | 1.7495 / 35.04 | element 8 |
| 15 | 75.913 | d15 | air |  |
| 16 | 440.857 | 3 | 1.6968 / 55.46 | element 9 |
| 17 | -84.366 | 0.3 | air |  |
| 18 | 44.843 | 5.2 | 1.62041 / 60.34 | element 10 |
| 19 | -60.544 | 1.5 | 1.70154 / 41.15 | element 11 |
| 20 | 93.897 | 0.3 | air |  |
| 21 | infinity | 0 | air | stop |
| 22 | 36.102 | 1.7 | 1.497 / 81.61 | element 12 |
| 23 | 29.323 | 58 | air |  |
| 24 | infinity | 10.3 | 1.497 / 81.61 | element 13 |
| 25 | -39.366 | 1.5 | air |  |
| 26 | -38.888 | 2.8 | 1.7495 / 35.04 | element 14 |
| 27 | -90.715 | 0.3 | air |  |
| 28 | 457.641 | 6 | 1.497 / 81.61 | element 15 |
| 29 | -92.979 | 0.3 | air |  |
| 30 | 115.076 | 5.5 | 1.497 / 81.61 | element 16 |
| 31 | -344.73 | 5 | air |  |
| 32 | infinity | 105.5 | 1.5168 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 97 | mm | 0.388 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.71 | mm | 0.0485 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.71 | mm | 0.0348 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 41 | mm | 0.164 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.71 | mm | 0.0348 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
