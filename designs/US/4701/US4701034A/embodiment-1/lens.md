# Zoom lens, 13 elements, 14 to 42 mm

- lens: US4701034A/embodiment-1
- source: US4701034A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 42
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Large aperture zoom lens system". It has
13 elements with spherical surfaces only. The focal length is 14 to 42 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14 | not given | not given | 0.6 | 17.4871 | 1.2558 | 23.305135 |
| 2 | 24.25 | not given | not given | 9.404 | 8.204 | 1.725 | 23.314069 |
| 3 | 42 | not given | not given | 16.075 | 2.434 | 0.855 | 23.286821 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.4589 | 1.16 | 1.80518 / 25.43 | element 1 |
| 2 | 28.8038 | 7.3 | 1.62012 / 49.66 | element 2 |
| 3 | -124.4191 | 0.17 | air |  |
| 4 | 28.038 | 5.6 | 1.62045 / 38.12 | element 3 |
| 5 | 194.2344 | d5 | air |  |
| 6 | 27.2667 | 1.04 | 1.7859 / 44.18 | element 4 |
| 7 | 10.3892 | 3.95 | air |  |
| 8 | -15.8056 | 1.04 | 1.70154 / 41.21 | element 5 |
| 9 | 13.5487 | 3.4 | 1.84666 / 23.88 | element 6 |
| 10 | -92.7796 | d10 | air |  |
| 11 | -11.9646 | 1 | 1.713 / 53.84 | element 7 |
| 12 | -42.5665 | d12 | air |  |
| 13 | -85.6664 | 2.7002 | 1.5927 / 35.29 | element 8 |
| 14 | -17.9449 | 0.8553 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 21.1736 | 4.5115 | 1.6223 / 53.2 | element 9 |
| 17 | -27.2639 | 0.21 | air |  |
| 18 | 14.3135 | 3.16 | 1.51742 / 52.41 | element 10 |
| 19 | 115.782 | 1.2 | air |  |
| 20 | -25.5498 | 1.6617 | 1.84666 / 23.88 | element 11 |
| 21 | 15.215 | 8.5579 | air |  |
| 22 | 2332.0237 | 4.2478 | 1.51112 / 60.48 | element 12 |
| 23 | -20.8501 | 0.1342 | air |  |
| 24 | 33.859 | 4.6445 | 1.48749 / 70.15 | element 13 |
| 25 | -61.6882 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.3 | mm | 0.0932 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.3 | mm | 0.0932 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.3 | mm | 0.0932 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
