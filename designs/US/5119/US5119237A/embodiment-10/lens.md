# Zoom lens, 11 elements, 6.181 to 34.916 mm, f/2 to 3.2

- lens: US5119237A/embodiment-10
- source: US5119237A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.181 to 34.916
- f_number: 2 to 3.2
- half_field_deg: 25.1 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 6.181 to 34.916 mm at f/2 to 3.2, with a half field of
25.1 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d9 | d17 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.181 | 2 | 25.1 | 1.1 | 18.259 | 8.307 | 1 | 2.227915 |
| 2 | 14.691 | not given | not given | 12.039 | 7.32 | 5.967 | 3.34 | 2.227859 |
| 3 | 34.916 | 3.2 | 4.7 | 18.359 | 1 | 1.509 | 7.798 | 2.227997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.4156 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 17.5554 | 3.7 | 1.72916 / 54.68 | element 2 |
| 3 | 299.8897 | d3 | air |  |
| 4 | -328.5711 | 0.8 | 1.834 / 37.16 | element 3 |
| 5 | 8.7329 | 1.98 | air |  |
| 6 | -11.3687 | 0.7 | 1.72342 / 38.03 | element 4 |
| 7 | 10.0021 | 2.8 | 1.84666 / 23.78 | element 5 |
| 8 | -23.3617 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 23.3201 | 2.7 | 1.65844 / 50.86 | element 6 |
| 11 | -20.0228 | 0.15 | air |  |
| 12 | 11.2746 | 2.9 | 1.58904 / 53.2 | element 7 |
| 13 | -167.1643 | 0.46 | air |  |
| 14 | -21.8933 | 6 | 1.80518 / 25.43 | element 8 |
| 15 | 10.7636 | 0.22 | air |  |
| 16 | 14.0734 | 2.8 | 1.58904 / 53.2 | element 9 |
| 17 | -15.8124 | d17 | air |  |
| 18 | 83.1097 | 1 | 1.801 / 34.97 | element 10 |
| 19 | 5.7463 | 0.34 | air |  |
| 20 | 7.6305 | 2.8 | 1.5927 / 35.29 | element 11 |
| 21 | -22.3407 | 1 | air |  |
| 22 | infinity | 2 | 1.51633 / 64.15 |  |
| 23 | infinity | 1 | air |  |
| 24 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.181 | mm | 0.0247 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 14.691 | mm | 0.0588 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 34.916 | mm | 0.14 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 14.5275). The
  printed middle focal length is the geometric mean of the two others, not that of the printed
  spaces.
