# Zoom lens, 11 elements, 6.18 to 34.919 mm, f/2 to 3.5

- lens: US5119237A/embodiment-12
- source: US5119237A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 34.919
- f_number: 2 to 3.5
- half_field_deg: 25.1 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 6.18 to 34.919 mm at f/2 to 3.5, with a half field of
25.1 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d18 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 2 | 25.1 | 1 | 18.42 | 12.68 | 1 | 1.320941 |
| 2 | 14.69 | not given | not given | 11.7 | 7.72 | 8.377 | 5.303 | 1.320923 |
| 3 | 34.919 | 3.5 | 4.7 | 18.42 | 1 | 1.609 | 12.072 | 1.320231 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.5467 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 19.5142 | 0.12 | air |  |
| 3 | 20.3207 | 3.5 | 1.72916 / 54.68 | element 2 |
| 4 | 122.6814 | d4 | air |  |
| 5 | 83.5379 | 0.9 | 1.84666 / 23.78 | element 3 |
| 6 | 7.6564 | 2.86 | air |  |
| 7 | -13.2999 | 0.8 | 1.58144 / 40.75 | element 4 |
| 8 | 10.296 | 3.3 | 1.84666 / 23.78 | element 5 |
| 9 | -28.6984 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 20.0754 | 2.3 | 1.65844 / 50.86 | element 6 |
| 12 | -75.9867 | 0.15 | air |  |
| 13 | 21.536 | 2 | 1.65844 / 50.86 | element 7 |
| 14 | 822.9372 | 0.15 | air |  |
| 15 | 20.7525 | 2.8 | 1.65844 / 50.86 | element 8 |
| 16 | -21.7699 | 0.09 | air |  |
| 17 | -19.0113 | 5 | 1.80518 / 25.43 | element 9 |
| 18 | 11.4051 | d18 | air |  |
| 19 | 9.4236 | 1 | 1.80518 / 25.43 | element 10 |
| 20 | 6.7197 | 0.43 | air |  |
| 21 | 9.2259 | 2.5 | 1.7352 / 41.08 | element 11 |
| 22 | -1096.7302 | 1.5 | air |  |
| 23 | infinity | 3.5 | 1.54771 / 62.83 |  |
| 24 | infinity | 1 | air |  |
| 25 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 14.69 | mm | 0.0588 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 34.919 | mm | 0.14 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 14.6004). The
  printed middle focal length is the geometric mean of the two others, not that of the printed
  spaces.
