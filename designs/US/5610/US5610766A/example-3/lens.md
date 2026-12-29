# Zoom lens, 16 elements, 28.942 to 103.891 mm, f/3.55 to 4.55

- lens: US5610766A/example-3
- source: US5610766A
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.942 to 103.891
- f_number: 3.55 to 4.55
- half_field_deg: 38.11 to 11.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zooming lens system". It has 16 elements
with spherical surfaces only. The focal length is 28.942 to 103.891 mm at f/3.55 to 4.55, with a
half field of 38.11 to 11.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.942 | 3.55 | 38.11 | 1 | 16.633 | 12.245 | 3.667 | 37.36902 |
| 2 | 54.201 | 4.05 | 21.39 | 12.749 | 7.945 | 5.788 | 10.018 | 48.63622 |
| 3 | 103.891 | 4.55 | 11.44 | 25.615 | 1.5 | 1 | 15.565 | 61.719926 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.4925 | 1.6 | 1.84666 / 23.78 | element 1 |
| 2 | 64.7318 | 5.4542 | 1.48749 / 70.2 | element 2 |
| 3 | -197.1783 | 0.15 | air |  |
| 4 | 39.2445 | 3.428 | 1.51633 / 64.15 | element 3 |
| 5 | 124.4768 | d5 | air |  |
| 6 | 69.5475 | 1.4 | 1.7725 / 49.66 | element 4 |
| 7 | 16.6047 | 4.6786 | air |  |
| 8 | 406.9742 | 2.8752 | 1.80518 / 25.43 | element 5 |
| 9 | -34.5144 | 1.3 | 1.804 / 46.57 | element 6 |
| 10 | 248.0973 | 1.5281 | air |  |
| 11 | -28.1648 | 1.2 | 1.6968 / 55.52 | element 7 |
| 12 | 65.7744 | 0.15 | air |  |
| 13 | 41.7365 | 1.5147 | 1.80518 / 25.43 | element 8 |
| 14 | -960.9249 | d14 | air |  |
| 15 | infinity | 0.6 | air | stop |
| 16 | 97.6263 | 1.68 | 1.7725 / 49.66 | element 9 |
| 17 | -73.3863 | 0.15 | air |  |
| 18 | 38.6793 | 1.9948 | 1.6968 / 55.52 | element 10 |
| 19 | 513.5959 | 1.5966 | air |  |
| 20 | -36.9343 | 1.2 | 1.84666 / 23.78 | element 11 |
| 21 | -215.5542 | d21 | air |  |
| 22 | 344.512 | 2.1699 | 1.48749 / 70.2 | element 12 |
| 23 | -49.4238 | 0.15 | air |  |
| 24 | 144.5597 | 1.8971 | 1.6968 / 55.52 | element 13 |
| 25 | -170.981 | 0.15 | air |  |
| 26 | 29.7954 | 4.3356 | 1.80518 / 25.43 | element 14 |
| 27 | 22.4853 | d27 | air |  |
| 28 | 574.0489 | 3.0684 | 1.60311 / 60.7 | element 15 |
| 29 | -33.7122 | 4.5291 | air |  |
| 30 | -20.8075 | 1.7 | 1.80518 / 25.43 | element 16 |
| 31 | -30.4814 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.942 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.369 | mm | 0.149 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 54.201 | mm | 0.217 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.636 | mm | 0.195 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 103.891 | mm | 0.416 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.72 | mm | 0.247 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
