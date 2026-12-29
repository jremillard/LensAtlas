# Zoom lens, 17 elements, 82 to 196 mm, f/2.88

- lens: US5309284A/embodiment-7
- source: US5309284A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 82 to 196
- f_number: 2.88
- half_field_deg: 15.18 to 6.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture telephoto zoom lens". It
has 17 elements with spherical surfaces only. The focal length is 82 to 196 mm at f/2.88, with a
half field of 15.18 to 6.14 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 21. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d20 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 82 | 2.88 | 15.18 | 3.5748 | 27.4422 | 17.5694 | 54.03066 |
| 2 | 196 | 2.88 | 6.14 | 40.2333 | 4.7004 | 3.6527 | 54.0305 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.943 | 3 | 1.75692 / 31.7 | element 1 |
| 2 | 66.968 | 12 | 1.49782 / 82.6 | element 2 |
| 3 | -591.842 | 11.5164 | air |  |
| 4 | 82.317 | 3.5 | 1.80458 / 25.5 | element 3 |
| 5 | 70.353 | 8 | 1.5168 / 64.1 | element 4 |
| 6 | 488.183 | 1.5452 | air |  |
| 7 | 380.326 | 3.5 | 1.6968 / 55.6 | element 5 |
| 8 | 157.177 | d8 | air |  |
| 9 | -265.131 | 2 | 1.64 / 60 | element 6 |
| 10 | 57.108 | 5.2 | air |  |
| 11 | -98.191 | 2 | 1.64 / 60 | element 7 |
| 12 | 38.71 | 5.6 | 1.7847 / 26.1 | element 8 |
| 13 | 1975.11 | 2.5 | air |  |
| 14 | -82.183 | 2.5 | 1.64 / 60 | element 9 |
| 15 | 162.906 | d15 | air |  |
| 16 | 348.643 | 3.8 | 1.51835 / 60.3 | element 10 |
| 17 | -94.431 | 0.2 | air |  |
| 18 | 149.791 | 7.8 | 1.51835 / 60.3 | element 11 |
| 19 | -44.134 | 2.3 | 1.7552 / 27.6 | element 12 |
| 20 | -114.778 | d20 | air |  |
| 21 | 33.083 | 7 | 1.49782 / 82.6 | element 13 |
| 22 | 93.501 | 0.2 | air |  |
| 23 | 44.457 | 5 | 1.53996 / 59.7 | element 14 |
| 24 | 79.986 | 1.5 | air |  |
| 25 | 71.472 | 3 | 1.80458 / 25.5 | element 15 |
| 26 | 36.691 | 17.6 | air |  |
| 27 | 66.042 | 5.5 | 1.62588 / 35.6 | element 16 |
| 28 | -77.523 | 4.45 | air |  |
| 29 | -30.215 | 3 | 1.79668 / 45.4 | element 17 |
| 30 | -85.754 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 196 | mm | 0.784 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54.0151 | mm | 0.216 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.0151 | mm | 0.216 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the third and the fourth lens group. It does not say at what
  distance, so surface 21 next to it is used.
