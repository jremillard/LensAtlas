# Zoom lens, 16 elements, 97 to 41 mm, f/3 to 2.99

- lens: US6028715A/embodiment-5
- source: US6028715A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 97 to 41
- f_number: 3 to 2.99
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Variable magnification optical system". It has 16
elements with spherical surfaces only. The focal length is 97 to 41 mm at f/3 to 2.99. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 97 | 3 | not given | 59.263 | 4 | 1.8 | 3.660588 |
| 2 | 60.5 | 2.93 | not given | 29.894 | 31.978 | 3.191 | 3.660373 |
| 3 | 41 | 2.99 | not given | 0.835 | 62.221 | 2.007 | 3.660779 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.414 | 4 | 1.80518 / 25.46 | element 1 |
| 2 | 105.906 | 8.8 | 1.62041 / 60.34 | element 2 |
| 3 | -5516.328 | 0.3 | air |  |
| 4 | 150.403 | 5 | 1.62041 / 60.34 | element 3 |
| 5 | 607.862 | d5 | air |  |
| 6 | 132.603 | 2.5 | 1.43388 / 95 | element 4 |
| 7 | 29.843 | 15.5 | air |  |
| 8 | -97.971 | 2 | 1.43388 / 95 | element 5 |
| 9 | 75.321 | 0.3 | air |  |
| 10 | 45.266 | 4 | 1.7495 / 35.04 | element 6 |
| 11 | 77.174 | d11 | air |  |
| 12 | -54.183 | 1.5 | 1.43388 / 95 | element 7 |
| 13 | 43.307 | 3 | air |  |
| 14 | 45.905 | 3 | 1.7495 / 35.04 | element 8 |
| 15 | 67.921 | 1.2 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 486.251 | 3 | 1.6968 / 55.46 | element 9 |
| 18 | -80.411 | 0.3 | air |  |
| 19 | 44.843 | 5.2 | 1.62041 / 60.34 | element 10 |
| 20 | -60.001 | 1.5 | 1.70154 / 41.15 | element 11 |
| 21 | 90.675 | 0.3 | air |  |
| 22 | 36.764 | 1.7 | 1.43388 / 95 | element 12 |
| 23 | 29.328 | 48 | air |  |
| 24 | 635.437 | 10.3 | 1.43388 / 95 | element 13 |
| 25 | -36.68 | 1.5 | air |  |
| 26 | -36.802 | 2.8 | 1.7495 / 35.04 | element 14 |
| 27 | -67.133 | 0.3 | air |  |
| 28 | 376.631 | 6 | 1.43388 / 95 | element 15 |
| 29 | -92.979 | 0.3 | air |  |
| 30 | 115.076 | 5.5 | 1.43388 / 95 | element 16 |
| 31 | -275.071 | 5 | air |  |
| 32 | infinity | 105.5 | 1.5168 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 97 | mm | 0.388 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.658 | mm | 0.0485 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.658 | mm | 0.0302 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 41 | mm | 0.164 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.658 | mm | 0.0205 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
