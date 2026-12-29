# Zoom lens, 15 elements, 152.93 to 294 mm, f/5.7

- lens: US6778329B2/embodiment-3
- source: US6778329B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 152.93 to 294
- f_number: 5.7
- half_field_deg: 12.9 to 6.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 152.93 to 294 mm at f/5.7, with a half field of 12.9 to
6.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d29 |
|---|---|---|---|---|---|---|
| 1 | 152.93 | 5.7 | 12.9 | 2 | 43.17 | 91.447567 |
| 2 | 200 | 5.7 | 9.8 | 9.58 | 26.85 | 100.190088 |
| 3 | 294 | 5.7 | 6.6 | 17.68 | 1.99 | 116.961957 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.084 | 2.5 | 1.71736 / 29.5 | element 1 |
| 2 | 96.856 | 0.2 | air |  |
| 3 | 98.019 | 8.18 | 1.497 / 81.6 | element 2 |
| 4 | -375.75 | 15.3 | air |  |
| 5 | 88.77 | 2.3 | 1.63636 / 35.4 | element 3 |
| 6 | 63.913 | 0.28 | air |  |
| 7 | 64.6 | 7.64 | 1.43875 / 95 | element 4 |
| 8 | 1213.586 | d8 | air |  |
| 9 | -1615.145 | 1.7 | 1.58313 / 59.4 | element 5 |
| 10 | 70.317 | 3.77 | air |  |
| 11 | -127.349 | 1.7 | 1.60311 / 60.7 | element 6 |
| 12 | 63.789 | 4.51 | 1.80518 / 25.4 | element 7 |
| 13 | -1526.602 | 1.41 | air |  |
| 14 | -123.843 | 1.7 | 1.7725 / 49.6 | element 8 |
| 15 | 328.908 | d15 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | 978.53 | 2.67 | 1.58913 / 61.2 | element 9 |
| 18 | -222.583 | 0.1 | air |  |
| 19 | 146.126 | 5.8 | 1.51633 / 64.1 | element 10 |
| 20 | -65.168 | 1.7 | 1.74077 / 27.8 | element 11 |
| 21 | -308.069 | 0.1 | air |  |
| 22 | 39.335 | 5.6 | 1.497 / 81.6 | element 12 |
| 23 | 126.463 | 8.33 | air |  |
| 24 | -15245.043 | 1.7 | 1.80518 / 25.4 | element 13 |
| 25 | 352.526 | 25.71 | air |  |
| 26 | 138.81 | 3 | 1.80518 / 25.4 | element 14 |
| 27 | -453.633 | 16.27 | air |  |
| 28 | -30.309 | 2.2 | 1.8061 / 40.9 | element 15 |
| 29 | -56.218 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 152.93 | mm | 0.612 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 91.44 | mm | 0.366 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 100.18 | mm | 0.401 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 116.94 | mm | 0.468 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 2 mm in front of surface 16 of the patent. It has its own row here, surface
  16, and the numbers of the surfaces behind it are one higher than in the patent. The space in
  front of it, d15, is 2 mm shorter than printed.
