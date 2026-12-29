# Zoom lens, 9 elements, 10.3 to 26.19 mm, f/2.3 to 2.66

- lens: US5119237A/embodiment-6
- source: US5119237A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 26.19
- f_number: 2.3 to 2.66
- half_field_deg: 22.2 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 10.3 to 26.19 mm at f/2.3 to 2.66, with a half field of
22.2 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.3 | 22.2 | 1 | 8.934 | 5.052 | 1 | 1.268544 |
| 2 | 16.398 | not given | not given | 5.103 | 4.831 | 3.176 | 2.876 | 1.26827 |
| 3 | 26.19 | 2.66 | 9.1 | 8.934 | 1 | 1.8 | 4.252 | 1.268532 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.1679 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 13.695 | 0.25 | air |  |
| 3 | 14.8428 | 4.4 | 1.7859 / 44.18 | element 2 |
| 4 | -104.4048 | d4 | air |  |
| 5 | 31.272 | 0.9 | 1.834 / 37.16 | element 3 |
| 6 | 8.1006 | 2.11 | air |  |
| 7 | -8.4781 | 0.8 | 1.6223 / 53.2 | element 4 |
| 8 | 12.1584 | 2.2 | 1.84666 / 23.78 | element 5 |
| 9 | -37.5548 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 13.8345 | 3 | 1.8061 / 40.95 | element 6 |
| 12 | -25.001 | 0.33 | air |  |
| 13 | -14.3814 | 6 | 1.80518 / 25.43 | element 7 |
| 14 | 16.9003 | 0.77 | air |  |
| 15 | 182.2337 | 2.7 | 1.617 / 62.79 | element 8 |
| 16 | -14.2223 | 0.2 | air |  |
| 17 | 20.1274 | 3 | 1.56873 / 63.16 | element 9 |
| 18 | -37.0475 | d18 | air |  |
| 19 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 20 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 21 | infinity | 11.5 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 16.398 | mm | 0.0656 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.105 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
