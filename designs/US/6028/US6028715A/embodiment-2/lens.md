# Zoom lens, 16 elements, 97 to 41 mm, f/3

- lens: US6028715A/embodiment-2
- source: US6028715A
- example: Embodiment 2, in text.md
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
| 1 | 97 | 3 | not given | 74.712 | 4 | 8 | 7.932473 |
| 2 | 60.5 | 3 | not given | 37.742 | 43.688 | 5.281 | 7.932733 |
| 3 | 41 | 3 | not given | 1 | 83.377 | 2.335 | 7.930907 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 304.404 | 4 | 1.80518 / 25.46 | element 1 |
| 2 | 140.694 | 8.8 | 1.62041 / 60.34 | element 2 |
| 3 | -3431.591 | 0.3 | air |  |
| 4 | 132.133 | 5 | 1.62041 / 60.34 | element 3 |
| 5 | 321.056 | d5 | air |  |
| 6 | 140.03 | 2.5 | 1.5817 / 69.75 | element 4 |
| 7 | 32.322 | 15 | air |  |
| 8 | -149.16 | 2 | 1.5817 / 69.75 | element 5 |
| 9 | 70.205 | 0.3 | air |  |
| 10 | 50.317 | 4.5 | 1.77551 / 37.9 | element 6 |
| 11 | 175.619 | d11 | air |  |
| 12 | -59.927 | 1.5 | 1.5817 / 69.75 | element 7 |
| 13 | 88.403 | 2 | air |  |
| 14 | 74.01 | 3 | 1.7495 / 35.04 | element 8 |
| 15 | 117.591 | d15 | air |  |
| 16 | -530.287 | 4 | 1.6968 / 55.46 | element 9 |
| 17 | -76.33 | 0.3 | air |  |
| 18 | 86.227 | 7.5 | 1.62041 / 60.34 | element 10 |
| 19 | -41.334 | 1.5 | 1.70154 / 41.15 | element 11 |
| 20 | -149.495 | 0 | air |  |
| 21 | infinity | 0.3 | air | stop |
| 22 | 29.544 | 2 | 1.5168 / 64.2 | element 12 |
| 23 | 27.906 | 69 | air |  |
| 24 | -74.12 | 10 | 1.497 / 81.61 | element 13 |
| 25 | -32.807 | 1.5 | air |  |
| 26 | -32.123 | 2.8 | 1.7495 / 35.04 | element 14 |
| 27 | -70.954 | 0.3 | air |  |
| 28 | 6887.527 | 6.5 | 1.497 / 81.61 | element 15 |
| 29 | -76.053 | 0.3 | air |  |
| 30 | 106.272 | 6.5 | 1.497 / 81.61 | element 16 |
| 31 | -194.921 | 5 | air |  |
| 32 | infinity | 97 | 1.5168 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 97 | mm | 0.388 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.931 | mm | 0.0485 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.931 | mm | 0.0317 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 41 | mm | 0.164 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.931 | mm | 0.0317 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
