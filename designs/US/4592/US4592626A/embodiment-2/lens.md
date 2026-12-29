# Zoom lens, 14 elements, 61.5 to 175.5 mm, f/4

- lens: US4592626A/embodiment-2
- source: US4592626A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 61.5 to 175.5
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 61.5 to 175.5 mm at f/4. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | s14 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 61.5 | 4 | not given | 6.141 | 35.273 | 20.409 | 5.746 | 53.678704 |
| 2 | 103.888 | 4 | not given | 27.191 | 19.392 | 10.144 | 11.362 | 53.69436 |
| 3 | 175.5 | 4 | not given | 42.078 | 2.137 | -0.401 | 18.072 | 53.728592 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.68 | 2.5 | 1.78472 / 25.7 | element 1 |
| 2 | 56.36 | 2 | air |  |
| 3 | 59.15 | 6 | 1.56873 / 63.2 | element 2 |
| 4 | 195.29 | 0.15 | air |  |
| 5 | 55.98 | 4.7 | 1.56965 / 49.3 | element 3 |
| 6 | 253.84 | d6 | air |  |
| 7 | -377.57 | 3.8 | 1.6228 / 57.1 | element 4 |
| 8 | -68.13 | 0.12 | air |  |
| 9 | 54.53 | 1.48 | 1.7859 / 44.2 | element 5 |
| 10 | 27.34 | 5.6 | air |  |
| 11 | -25.31 | 1.48 | 1.7725 / 49.7 | element 6 |
| 12 | 55.99 | 1.2 | air |  |
| 13 | 64.98 | 4.1 | 1.84666 / 23.9 | element 7 |
| 14 | -119.67 | d14 | air |  |
| 15 | -396.99 | 3.8 | 1.48749 / 70.2 | element 8 |
| 16 | -44.98 | 0.12 | air |  |
| 17 | 85.66 | 3 | 1.48749 / 70.2 | element 9 |
| 18 | -207.78 | 0.12 | air |  |
| 19 | 21.78 | 6.45 | 1.48749 / 70.2 | element 10 |
| 20 | 48.17 | 5.2 | air |  |
| 21 | -3970.3 | 1.8 | 1.78472 / 25.7 | element 11 |
| 22 | 24.03 | 2.2 | air |  |
| 23 | 41.78 | 4.5 | 1.64769 / 33.8 | element 12 |
| 24 | -72.94 | d24 | air |  |
| 25 | 1192.6 | 4 | 1.5927 / 35.3 | element 13 |
| 26 | -168.94 | 3 | air |  |
| 27 | -42.25 | 2 | 1.7725 / 49.7 | element 14 |
| 28 | -127.95 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.5 | mm | 0.246 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 53.7 | mm | 0.215 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 103.888 | mm | 0.416 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.7 | mm | 0.215 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 175.5 | mm | 0.702 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.7 | mm | 0.215 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent says that it is fixed at 110.5 from the image. The distances s14 are calculated
  from this and a back focus of 53.7.
- Stop: at the longest focal length this falls 0.401 in front of the center of surface 14. That
  surface curves away from the stop, and the printed values are rounded.
