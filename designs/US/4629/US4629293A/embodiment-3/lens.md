# Zoom lens, 16 elements, 8 to 64 mm

- lens: US4629293A/embodiment-3
- source: US4629293A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 64
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 8 to 64 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | not given | not given | 1.0304 | 26.721 | 3.8445 | 19.998963 |
| 2 | 22.63 | not given | not given | 18.366 | 7.724 | 5.504 | 20.000934 |
| 3 | 64 | not given | not given | 27.789 | 3.3 | 0.518 | 19.993522 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.4999 | 1.87 | 1.78472 / 25.71 | element 1 |
| 2 | 39.5121 | 13.8 | 1.62299 / 58.14 | element 2 |
| 3 | -393.4583 | 0.15 | air |  |
| 4 | 38.6529 | 8.2 | 1.62041 / 60.27 | element 3 |
| 5 | 151.0703 | d5 | air |  |
| 6 | 204.0839 | 0.9 | 1.734 / 51.49 | element 4 |
| 7 | 12.9841 | 5 | air |  |
| 8 | -22.3059 | 1 | 1.72 / 50.25 | element 5 |
| 9 | 13.0696 | 4.1 | 1.80518 / 25.43 | element 6 |
| 10 | -167.896 | d10 | air |  |
| 11 | -18.6243 | 1 | 1.6968 / 55.52 | element 7 |
| 12 | -188.2149 | d12 | air |  |
| 13 | -65.9779 | 3.4952 | 1.51112 / 60.48 | element 8 |
| 14 | -20.4085 | 0.15 | air |  |
| 15 | 79.0399 | 3.5 | 1.51742 / 52.41 | element 9 |
| 16 | -39.7602 | 5 | air |  |
| 17 | infinity | 1.4 | air | stop |
| 18 | 39.8039 | 3.4 | 1.51633 / 64.15 | element 10 |
| 19 | -87.3157 | 2.25 | air |  |
| 20 | -21.4971 | 1.3542 | 1.80518 / 25.43 | element 11 |
| 21 | -43.0238 | 7.4556 | air |  |
| 22 | 50.3713 | 4.5196 | 1.7859 / 44.18 | element 12 |
| 23 | -140.0701 | 1.3104 | 1.78472 / 25.71 | element 13 |
| 24 | 27.3364 | 2.8253 | air |  |
| 25 | -2773.1584 | 3.0001 | 1.51633 / 64.15 | element 14 |
| 26 | -34.8803 | 0.1513 | air |  |
| 27 | 92.5212 | 4.503 | 1.51633 / 64.15 | element 15 |
| 28 | -26.0676 | 0.1543 | air |  |
| 29 | 21.9704 | 2.9769 | 1.51454 / 54.69 | element 16 |
| 30 | 50.7233 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 22.63 | mm | 0.0905 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88 | mm | 0.0113 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88 | mm | 0.032 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 19.999),
  `bf_2` (calculated 20.0009), `bf_3` (calculated 19.9935). The patent means something else, or the
  number was misread.
