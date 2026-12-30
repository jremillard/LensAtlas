# Zoom lens, 12 elements, 39.945 to 102.429 mm, f/4.66 to 6.38

- lens: US4822152A/embodiment-6
- source: US4822152A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.945 to 102.429
- f_number: 4.66 to 6.38
- half_field_deg: 28.44 to 11.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high-vari-focal ratio zoom lens
system". It has 12 elements with spherical surfaces only. The focal length is 39.945 to 102.429 mm
at f/4.66 to 6.38, with a half field of 28.44 to 11.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 39.945 | 4.66 | 28.4385 | 1.901 | 12.304 | 19.528 | 11.050312 |
| 2 | not given | not given | not given | 7.433 | 6.773 | 10.884 | 28.094672 |
| 3 | 102.429 | 6.38 | 11.9255 | 11.404 | 2.801 | 2.394 | 56.841648 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 348.7083 | 1.5 | 1.84666 / 23.88 | element 1 |
| 2 | 49.8456 | 0.88 | air |  |
| 3 | 101.849 | 3.57 | 1.6968 / 56.49 | element 2 |
| 4 | -205.083 | 0.2 | air |  |
| 5 | 27.8469 | 4.5 | 1.53358 / 51.56 | element 3 |
| 6 | -712.6568 | d6 | air |  |
| 7 | -90.3467 | 1.3 | 1.7725 / 49.66 | element 4 |
| 8 | 14.7553 | 0.655 | air |  |
| 9 | 15.6373 | 2.85 | 1.80518 / 25.43 | element 5 |
| 10 | 69.0344 | 1.4101 | air |  |
| 11 | -67.435 | 1.3 | 1.72916 / 54.68 | element 6 |
| 12 | 164.8495 | d12 | air |  |
| 13 | infinity | 1.9126 | air | stop |
| 14 | -490.4177 | 2.5985 | 1.6393 / 44.88 | element 7 |
| 15 | -27.808 | 0.1624 | air |  |
| 16 | 18.8801 | 3.432 | 1.56873 / 63.16 | element 8 |
| 17 | -57.4396 | 1.15 | air |  |
| 18 | -24.3014 | 1.6178 | 1.80518 / 25.43 | element 9 |
| 19 | 32.9383 | 2.3623 | air |  |
| 20 | 381.4716 | 3.2322 | 1.56444 / 43.78 | element 10 |
| 21 | -18.6397 | d21 | air |  |
| 22 | -55.1813 | 3.65 | 1.7847 / 26.3 | element 11 |
| 23 | -22.3069 | 2.6559 | air |  |
| 24 | -18.0126 | 1.6014 | 1.795 / 45.29 | element 12 |
| 25 | 421.6795 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.945 | mm | 0.16 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 102.429 | mm | 0.41 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Middle position: the patent prints the distances but no focal length. Calculated: 63.95 mm.
