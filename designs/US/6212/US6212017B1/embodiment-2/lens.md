# Zoom lens, 15 elements, 36.12 to 101.89 mm, f/3.1 to 3.6

- lens: US6212017B1/embodiment-2
- source: US6212017B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.12 to 101.89
- f_number: 3.1 to 3.6
- half_field_deg: 32.3 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Soft focus lens systems". It has
15 elements with spherical surfaces only. The focal length is 36.12 to 101.89 mm at f/3.1 to 3.6,
with a half field of 32.3 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 36.12 | 3.1 | 32.3 | 0.99 | 20.81 | 5.65 | 38.353834 |
| 2 | 70.01 | 3.5 | 16.9 | 17.38 | 8.44 | 1.18 | 46.733646 |
| 3 | 101.89 | 3.6 | 11.7 | 25.64 | 1 | 0.8 | 49.072111 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.692 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 48.02 | 8.8 | 1.6968 / 55.5 | element 2 |
| 3 | 206.063 | 0.1 | air |  |
| 4 | 55.454 | 5.9 | 1.757 / 47.8 | element 3 |
| 5 | 256.388 | d5 | air |  |
| 6 | 207.783 | 1.7 | 1.83481 / 42.7 | element 4 |
| 7 | 25.867 | 0.54 | air |  |
| 8 | 26.913 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 18.155 | 8.08 | air |  |
| 10 | -43.965 | 1.3 | 1.72916 / 54.7 | element 6 |
| 11 | 50.721 | 0.15 | air |  |
| 12 | 36.336 | 3.4 | 1.80518 / 25.4 | element 7 |
| 13 | -161.141 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop in the patent, stop |
| 15 | 54.706 | 2.7 | 1.6968 / 55.5 | 14 in the patent, element 8 |
| 16 | 2926.617 | d16 | air | 15 in the patent |
| 17 | 23.722 | 4.47 | 1.8061 / 40.9 | 16 in the patent, element 9 |
| 18 | -166.959 | 1.82 | air | 17 in the patent |
| 19 | -59.918 | 1.35 | 1.80518 / 25.4 | 18 in the patent, element 10 |
| 20 | 35.127 | 4.65 | air | 19 in the patent |
| 21 | 43.126 | 1.25 | 1.8061 / 40.9 | 20 in the patent, element 11 |
| 22 | 20.277 | 4.07 | 1.48749 / 70.2 | 21 in the patent, element 12 |
| 23 | -249.542 | 6.13 | air | 22 in the patent |
| 24 | -231.317 | 4.39 | 1.6223 / 53.2 | 23 in the patent, element 13 |
| 25 | -23.389 | 3.8 | air | 24 in the patent |
| 26 | -16.846 | 1.5 | 1.83481 / 42.7 | 25 in the patent, element 14 |
| 27 | -43.553 | 0.1 | air | 26 in the patent |
| 28 | 128.272 | 3.5 | 1.65844 / 50.9 | 27 in the patent, element 15 |
| 29 | -84.587 | d29 | air | 28 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.12 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.35 | mm | 0.153 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70.01 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.73 | mm | 0.187 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.89 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.06 | mm | 0.196 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
