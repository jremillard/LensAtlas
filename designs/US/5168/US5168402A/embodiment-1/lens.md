# Zoom lens, 9 elements, 9.263 to 26.218 mm, f/2.7

- lens: US5168402A/embodiment-1
- source: US5168402A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.263 to 26.218
- f_number: 2.7
- half_field_deg: 24.4 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 9 elements
with spherical surfaces only. The focal length is 9.263 to 26.218 mm at f/2.7, with a half field of
24.4 to 9.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.263 | 2.7 | 24.4 | 0.6 | 0.93 | 13.76 | 0.06831 |
| 2 | 15.192 | 2.7 | not given | 7.25 | 1.47 | 6.57 | 0.146505 |
| 3 | 26.218 | 2.7 | 9.1 | 13.19 | 0.8 | 1.3 | 0.152069 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.625 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 15.82 | 0.43 | air |  |
| 3 | 17.493 | 4.8 | 1.6968 / 55.52 | element 2 |
| 4 | infinity | d4 | air |  |
| 5 | 119.748 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.057 | 2.4 | air |  |
| 7 | -21.012 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 25.927 | d8 | air |  |
| 9 | 17.35 | 2 | 1.84666 / 23.78 | element 5 |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 10.772 | 4.6 | 1.7495 / 35.27 | element 6 |
| 13 | -16.544 | 0.21 | air |  |
| 14 | -11.348 | 1 | 1.84666 / 23.78 | element 7 |
| 15 | 11.348 | 2.62 | air |  |
| 16 | 43.09 | 3.2 | 1.6968 / 55.52 | element 8 |
| 17 | -12.182 | 0.15 | air |  |
| 18 | 43.592 | 2.2 | 1.6968 / 55.52 | element 9 |
| 19 | -56.152 | 4.95 | air |  |
| 20 | infinity | 7.9 | 1.51633 / 64.15 |  |
| 21 | infinity | 1.2 | 1.51633 / 64.15 |  |
| 22 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 23 | infinity | 0.9 | air |  |
| 24 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 25 | infinity | 0.31 | air |  |
| 26 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.263 | mm | 0.0371 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 15.192 | mm | 0.0608 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 26.218 | mm | 0.105 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
