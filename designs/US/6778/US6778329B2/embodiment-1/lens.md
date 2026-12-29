# Zoom lens, 15 elements, 152.91 to 294 mm, f/5.7

- lens: US6778329B2/embodiment-1
- source: US6778329B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 152.91 to 294
- f_number: 5.7
- half_field_deg: 12.8 to 6.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 152.91 to 294 mm at f/5.7, with a half field of 12.8 to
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
| 1 | 152.91 | 5.7 | 12.8 | 4.55 | 40.74 | 90.714439 |
| 2 | 200 | 5.7 | 9.7 | 12.77 | 25.61 | 97.636532 |
| 3 | 294 | 5.7 | 6.6 | 20.76 | 2.02 | 113.240174 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.567 | 2.6 | 1.72825 / 28.5 | element 1 |
| 2 | 101.001 | 0.2 | air |  |
| 3 | 102.442 | 7.78 | 1.497 / 81.6 | element 2 |
| 4 | -455.02 | 13.75 | air |  |
| 5 | 93.21 | 2.4 | 1.62588 / 35.7 | element 3 |
| 6 | 59.489 | 0.27 | air |  |
| 7 | 59.954 | 8.11 | 1.497 / 81.6 | element 4 |
| 8 | 1219.994 | d8 | air |  |
| 9 | 662.798 | 1.8 | 1.6935 / 53.2 | element 5 |
| 10 | 68.719 | 3.73 | air |  |
| 11 | -113.449 | 1.8 | 1.6779 / 55.3 | element 6 |
| 12 | 60.403 | 4.86 | 1.80518 / 25.4 | element 7 |
| 13 | -318.105 | 1.25 | air |  |
| 14 | -100.33 | 1.8 | 1.7725 / 49.6 | element 8 |
| 15 | 580.386 | d15 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | 742.799 | 2.88 | 1.6968 / 55.5 | element 9 |
| 18 | -197.523 | 0.1 | air |  |
| 19 | 166.711 | 5.42 | 1.51633 / 64.1 | element 10 |
| 20 | -74.997 | 1.8 | 1.80518 / 25.4 | element 11 |
| 21 | -192.798 | 0.62 | air |  |
| 22 | 39.454 | 5.2 | 1.48749 / 70.2 | element 12 |
| 23 | 106.117 | 6.19 | air |  |
| 24 | -537.502 | 1.8 | 1.80518 / 25.4 | element 13 |
| 25 | 239.534 | 27.25 | air |  |
| 26 | 136.649 | 4.2 | 1.60342 / 38 | element 14 |
| 27 | -103.545 | 17.76 | air |  |
| 28 | -32.608 | 2.2 | 1.6968 / 55.5 | element 15 |
| 29 | -88.75 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 152.91 | mm | 0.612 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 90.69 | mm | 0.363 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 97.59 | mm | 0.39 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 113.2 | mm | 0.453 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 2 mm in front of surface 16 of the patent. It has its own row here, surface
  16, and the numbers of the surfaces behind it are one higher than in the patent. The space in
  front of it, d15, is 2 mm shorter than printed.
