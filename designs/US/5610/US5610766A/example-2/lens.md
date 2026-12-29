# Zoom lens, 16 elements, 29.484 to 103.726 mm, f/3.55 to 4.55

- lens: US5610766A/example-2
- source: US5610766A
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.484 to 103.726
- f_number: 3.55 to 4.55
- half_field_deg: 37.78 to 11.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zooming lens system". It has 16 elements
with spherical surfaces only. The focal length is 29.484 to 103.726 mm at f/3.55 to 4.55, with a
half field of 37.78 to 11.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.484 | 3.55 | 37.78 | 1 | 17.853 | 14.724 | 4.692 | 37.03541 |
| 2 | 54.209 | 4.05 | 21.38 | 12.076 | 8.824 | 6.053 | 12.897 | 47.229481 |
| 3 | 103.726 | 4.55 | 11.45 | 25.957 | 1.5 | 1 | 15.746 | 59.560032 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.7596 | 1.6 | 1.84666 / 23.78 | element 1 |
| 2 | 59.9852 | 5.8 | 1.60311 / 60.7 | element 2 |
| 3 | -347.2283 | 0.15 | air |  |
| 4 | 45.274 | 3.9 | 1.48749 / 70.2 | element 3 |
| 5 | 156.901 | d5 | air |  |
| 6 | 120.92 | 1.4 | 1.7725 / 49.66 | element 4 |
| 7 | 18.721 | 4.0242 | air |  |
| 8 | 3047.8572 | 2.6461 | 1.80518 / 25.43 | element 5 |
| 9 | -37.0378 | 1.3 | 1.804 / 46.57 | element 6 |
| 10 | 228.3308 | 1.95 | air |  |
| 11 | -33.7906 | 1.2 | 1.6968 / 55.52 | element 7 |
| 12 | 65.9533 | 0.15 | air |  |
| 13 | 43.6355 | 1.8 | 1.80518 / 25.43 | element 8 |
| 14 | -501.3406 | d14 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 90.9139 | 1.7377 | 1.7725 / 49.66 | element 9 |
| 17 | -85.1481 | 0.15 | air |  |
| 18 | 41.4589 | 2.0872 | 1.60311 / 60.7 | element 10 |
| 19 | -4112.6141 | 1.6096 | air |  |
| 20 | -35.8521 | 1.2 | 1.84666 / 23.78 | element 11 |
| 21 | -150.4069 | d21 | air |  |
| 22 | 105.1716 | 2.933 | 1.6516 / 58.52 | element 12 |
| 23 | -58.0262 | 0.15 | air |  |
| 24 | 26.8682 | 4.1072 | 1.84666 / 23.88 | element 13 |
| 25 | 22.0074 | d25 | air |  |
| 26 | -210.2986 | 2.6654 | 1.48749 / 70.2 | element 14 |
| 27 | -38.0554 | 0.15 | air |  |
| 28 | 254.169 | 2.3166 | 1.60311 / 60.7 | element 15 |
| 29 | -104.053 | 5.1336 | air |  |
| 30 | -23.325 | 1.5 | 1.84666 / 23.78 | element 16 |
| 31 | -33.9547 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.484 | mm | 0.118 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.035 | mm | 0.148 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 54.209 | mm | 0.217 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.23 | mm | 0.189 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 103.726 | mm | 0.415 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.559 | mm | 0.238 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
