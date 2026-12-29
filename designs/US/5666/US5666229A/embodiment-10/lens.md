# Zoom lens, 10 elements, 38.805 to 110.512 mm, f/4.3 to 8.2

- lens: US5666229A/embodiment-10
- source: US5666229A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.805 to 110.512
- f_number: 4.3 to 8.2
- half_field_deg: 28.9 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 38.805 to 110.512 mm at f/4.3 to 8.2,
with a half field of 28.9 to 10.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8047 | 4.3 | 28.9 | 2.1349 | 3.8931 | 2.7628 | 15.6901 | 9.768808 |
| 2 | 110.512 | 8.2 | 10.7 | 16.3181 | 1.3814 | 5.2744 | 1.5069 | 52.3196 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.6786 | 3.893 | 1.5186 / 69.98 | element 1 |
| 2 | -42.1558 | 1.507 | 1.86074 / 23.01 | element 2 |
| 3 | -73.5641 | d3 | air |  |
| 4 | -22.9014 | 1.256 | 1.79668 / 45.37 | element 3 |
| 5 | 16.3256 | 0.879 | air |  |
| 6 | 17.068 | 2.134 | 1.80518 / 25.35 | element 4 |
| 7 | 99.5856 | d7 | air |  |
| 8 | -3716.4597 | 1.884 | 1.717 / 48.04 | element 5 |
| 9 | -30.9835 | d9 | air |  |
| 10 | infinity | 1.884 | air | stop |
| 11 | 45.5012 | 3.518 | 1.5186 / 69.98 | element 6 |
| 12 | -10.4209 | 1.507 | 1.80518 / 25.35 | element 7 |
| 13 | -18.0293 | d13 | air |  |
| 14 | -73.3316 | 3.14 | 1.80518 / 35.35 | element 8 |
| 15 | -26.0305 | 2.13 | air |  |
| 16 | -34.1206 | 1.381 | 1.84042 / 43.35 | element 9 |
| 17 | -76.7867 | 3.316 | air |  |
| 18 | -17.1995 | 1.507 | 1.77279 / 49.45 | element 10 |
| 19 | -4504.6071 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8047 | mm | 0.155 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 110.512 | mm | 0.442 | printed | lens table of Embodiment 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.7703 | mm | 0.0391 | printed | lens table of Embodiment 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.3283 | mm | 0.209 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
