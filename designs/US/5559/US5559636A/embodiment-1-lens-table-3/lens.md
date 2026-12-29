# Zoom lens, 11 elements, 36.05 to 68 mm, f/2.8 to 3.9

- lens: US5559636A/embodiment-1-lens-table-3
- source: US5559636A
- example: Embodiment 1 lens table 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.05 to 68
- f_number: 2.8 to 3.9
- half_field_deg: 31.1 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 36.05 to 68 mm at f/2.8 to 3.9, with a
half field of 31.1 to 17.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 36.05 | 2.8 | 31.1 | 3.5 | 11.6 | 8.458232 |
| 2 | 50 | 3.5 | 23.1 | 6.65 | 7.06 | 19.27458 |
| 3 | 68 | 3.9 | 17.3 | 10.17 | 3.74 | 32.259241 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 109.368 | 0.42 | air |  |
| 3 | 82.723 | 4.8 | 1.58913 / 61.2 | element 2 |
| 4 | -43.06 | 0.1 | air |  |
| 5 | 45.527 | 2.78 | 1.58913 / 61.2 | element 3 |
| 6 | 648.48 | d6 | air |  |
| 7 | -23.356 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 45.23 | 3 | 1.80518 / 25.4 | element 5 |
| 9 | -54.641 | 6.05 | air |  |
| 10 | infinity | 1 | air | stop in the patent, stop |
| 11 | 52.301 | 6.7 | 1.51633 / 64.1 | 10 in the patent, element 6 |
| 12 | -13.035 | 1.5 | 1.80518 / 25.4 | 11 in the patent, element 7 |
| 13 | -23.973 | 0.1 | air | 12 in the patent |
| 14 | 91.465 | 3 | 1.58913 / 61.2 | 13 in the patent, element 8 |
| 15 | -40.623 | d15 | air | 14 in the patent |
| 16 | -87.414 | 3.8 | 1.80518 / 25.4 | 15 in the patent, element 9 |
| 17 | -24.533 | 1.86 | air | 16 in the patent |
| 18 | -23.7 | 1.3 | 1.834 / 37.2 | 17 in the patent, element 10 |
| 19 | -100.63 | 4.31 | air | 18 in the patent |
| 20 | -17.903 | 1.4 | 1.7725 / 49.6 | 19 in the patent, element 11 |
| 21 | -711.363 | d21 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.05 | mm | 0.144 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.45 | mm | 0.0338 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.25 | mm | 0.077 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.24 | mm | 0.129 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
