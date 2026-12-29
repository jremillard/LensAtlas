# Zoom lens, 15 elements, 8 to 64 mm

- lens: US4629293A/embodiment-1
- source: US4629293A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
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

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | not given | not given | 2.3617 | 29.7663 | 1.3468 | 20.000039 |
| 2 | 22.63 | not given | not given | 19.733 | 8.055 | 5.687 | 19.9999 |
| 3 | 64 | not given | not given | 29.339 | 2.789 | 1.347 | 19.999874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.4735 | 1.87 | 1.80518 / 25.43 | element 1 |
| 2 | 43.681 | 12.7 | 1.62041 / 60.27 | element 2 |
| 3 | -277.9006 | 0.15 | air |  |
| 4 | 39.2589 | 7.22 | 1.62041 / 60.27 | element 3 |
| 5 | 120.0813 | d5 | air |  |
| 6 | 95.3684 | 0.7 | 1.72916 / 54.68 | element 4 |
| 7 | 14.9068 | 5.5 | air |  |
| 8 | -21.3833 | 0.7 | 1.6968 / 55.52 | element 5 |
| 9 | 14.2396 | 2.7 | 1.84666 / 23.88 | element 6 |
| 10 | 47.8333 | d10 | air |  |
| 11 | -16.6399 | 1.2 | 1.6968 / 55.52 | element 7 |
| 12 | -41.6382 | d12 | air |  |
| 13 | -335.6182 | 3.2 | 1.51454 / 54.69 | element 8 |
| 14 | -23.9469 | 0.1 | air |  |
| 15 | 67.8923 | 3.2 | 1.51454 / 54.69 | element 9 |
| 16 | -38.1862 | 5 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 33.5096 | 3.7618 | 1.56873 / 63.16 | element 10 |
| 19 | -204.098 | 2.45 | air |  |
| 20 | -20.1993 | 1.4443 | 1.80518 / 25.43 | element 11 |
| 21 | -66.5246 | 3.5 | air |  |
| 22 | 112.4502 | 2.0593 | 1.84666 / 23.88 | element 12 |
| 23 | 36.7424 | 3.8 | air |  |
| 24 | -165.7742 | 3.12 | 1.48749 / 70.15 | element 13 |
| 25 | -26.2172 | 0.1 | air |  |
| 26 | 73.7974 | 4.14 | 1.48749 / 70.15 | element 14 |
| 27 | -29.3976 | 0.15 | air |  |
| 28 | 23.2052 | 4 | 1.48749 / 70.15 | element 15 |
| 29 | 332.8647 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 22.63 | mm | 0.0905 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88 | mm | 0.0113 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88 | mm | 0.032 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 20), `bf_2`
  (calculated 19.9999), `bf_3` (calculated 19.9999). The patent means something else, or the number
  was misread.
