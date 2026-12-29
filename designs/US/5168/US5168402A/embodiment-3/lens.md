# Zoom lens, 9 elements, 10.311 to 26.211 mm, f/2.7

- lens: US5168402A/embodiment-3
- source: US5168402A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.311 to 26.211
- f_number: 2.7
- half_field_deg: 22.2 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 9 elements
with spherical surfaces only. The focal length is 10.311 to 26.211 mm at f/2.7, with a half field of
22.2 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 10.311 | 2.7 | 22.2 | 1.01 | 0.82 | 13.17 | 1.282597 |
| 2 | 16.425 | 2.7 | not given | 7.69 | 1.76 | 5.55 | 1.310777 |
| 3 | 26.211 | 2.7 | 9.1 | 13.2 | 0.8 | 1 | 1.287471 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.68 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 16.863 | 0.28 | air |  |
| 3 | 18.133 | 4.6 | 1.72916 / 54.68 | element 2 |
| 4 | infinity | d4 | air |  |
| 5 | 42.405 | 0.9 | 1.6968 / 56.49 | element 3 |
| 6 | 9.169 | 2.59 | air |  |
| 7 | -14.202 | 0.8 | 1.617 / 62.79 | element 4 |
| 8 | 66.699 | d8 | air |  |
| 9 | 27.136 | 1.7 | 1.84666 / 23.78 | element 5 |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | 30.385 | 2.1 | 1.7847 / 26.22 | element 6 |
| 13 | -15.233 | 0.35 | air |  |
| 14 | -8.619 | 4.55 | 1.80518 / 25.43 | element 7 |
| 15 | 22.832 | 0.07 | air |  |
| 16 | 27.008 | 3.4 | 1.617 / 62.79 | element 8 |
| 17 | -10.322 | 0.15 | air |  |
| 18 | 56.56 | 2.1 | 1.60311 / 60.7 | element 9 |
| 19 | -26.448 | 13.8 | air |  |
| 20 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 21 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.311 | mm | 0.0412 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 16.425 | mm | 0.0657 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 26.211 | mm | 0.105 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
