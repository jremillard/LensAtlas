# Zoom lens, 12 elements, 39.946 to 102.429 mm, f/4.66 to 6.38

- lens: US4822152A/embodiment-5
- source: US4822152A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.946 to 102.429
- f_number: 4.66 to 6.38
- half_field_deg: 28.44 to 11.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high-vari-focal ratio zoom lens
system". It has 12 elements with spherical surfaces only. The focal length is 39.946 to 102.429 mm
at f/4.66 to 6.38, with a half field of 28.44 to 11.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 39.946 | 4.66 | 28.4385 | 2.237 | 11.564 | 19.142 | 10.684078 |
| 2 | not given | not given | not given | 6.756 | 7.045 | 11.05 | 28.279048 |
| 3 | 102.429 | 6.38 | 11.9255 | 10.802 | 2.999 | 4.1 | 54.440435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 348.9483 | 1.5 | 1.84666 / 23.88 | element 1 |
| 2 | 44.3968 | 0.88 | air |  |
| 3 | 62.5952 | 3.57 | 1.6968 / 55.52 | element 2 |
| 4 | -3799.1113 | 0.2 | air |  |
| 5 | 30.0416 | 4.5 | 1.53358 / 51.56 | element 3 |
| 6 | -151.7917 | d6 | air |  |
| 7 | -58.1221 | 1.3 | 1.7725 / 49.66 | element 4 |
| 8 | 14.6035 | 2.85 | 1.80518 / 25.43 | element 5 |
| 9 | 70.0508 | 1.9 | air |  |
| 10 | -42.0914 | 1.3 | 1.72916 / 54.68 | element 6 |
| 11 | -211.0582 | d11 | air |  |
| 12 | infinity | 1.9126 | air | stop |
| 13 | 464.2233 | 2.5985 | 1.6393 / 44.88 | element 7 |
| 14 | -28.1184 | 0.1624 | air |  |
| 15 | 20.4165 | 3.432 | 1.56873 / 63.16 | element 8 |
| 16 | -70.3713 | 1.1513 | air |  |
| 17 | -23.5502 | 1.6178 | 1.80518 / 25.43 | element 9 |
| 18 | 39.3683 | 2.3623 | air |  |
| 19 | 227.2457 | 3.2322 | 1.56444 / 43.78 | element 10 |
| 20 | -18.6168 | d20 | air |  |
| 21 | -46.0692 | 3.65 | 1.7847 / 26.3 | element 11 |
| 22 | -21.2145 | 2.6559 | air |  |
| 23 | -17.1771 | 1.6014 | 1.7859 / 44.18 | element 12 |
| 24 | 421.0666 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.946 | mm | 0.16 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 102.429 | mm | 0.41 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Middle position: the patent prints the distances but no focal length. Calculated: 63.95 mm.
