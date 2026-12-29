# Zoom lens, 16 elements, 8 to 64 mm

- lens: US4629293A/embodiment-6
- source: US4629293A
- example: Embodiment 6, in text.md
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | not given | not given | 2.3623 | 29.766 | 1.3466 | 19.999886 |
| 2 | 22.63 | not given | not given | 19.731 | 8.056 | 5.688 | 19.999755 |
| 3 | 64 | not given | not given | 29.34 | 2.788 | 1.346 | 20.000397 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.6607 | 1.87 | 1.80518 / 25.43 | element 1 |
| 2 | 44.1287 | 13 | 1.6516 / 58.67 | element 2 |
| 3 | -149.8822 | 0.15 | air |  |
| 4 | 34.6072 | 7.3 | 1.6393 / 44.88 | element 3 |
| 5 | 80.9068 | d5 | air |  |
| 6 | 58.3741 | 0.7 | 1.72916 / 54.68 | element 4 |
| 7 | 14.3017 | 5.5 | air |  |
| 8 | -18.8888 | 0.7 | 1.6968 / 55.52 | element 5 |
| 9 | 14.9872 | 2.7 | 1.84666 / 23.88 | element 6 |
| 10 | 53.0165 | d10 | air |  |
| 11 | -18.2358 | 1.2 | 1.6968 / 55.52 | element 7 |
| 12 | -52.8345 | d12 | air |  |
| 13 | -74.8377 | 3.2 | 1.54072 / 47.2 | element 8 |
| 14 | -22.4834 | 0.1 | air |  |
| 15 | 152.9197 | 3.2 | 1.54072 / 47.2 | element 9 |
| 16 | -39.3445 | 5 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 39.652 | 4.3 | 1.6223 / 53.2 | element 10 |
| 19 | -57.757 | 1.15 | air |  |
| 20 | -29.316 | 1 | 1.80518 / 25.43 | element 11 |
| 21 | -45.9397 | 0.1 | air |  |
| 22 | 24.0615 | 2.8 | 1.51633 / 64.15 | element 12 |
| 23 | 77.5326 | 3.03 | air |  |
| 24 | -27.9904 | 1.81 | 1.80518 / 25.43 | element 13 |
| 25 | 28.3194 | 4.3 | air |  |
| 26 | -93.637 | 2.84 | 1.51633 / 64.15 | element 14 |
| 27 | -24.5049 | 0.1 | air |  |
| 28 | -2112.8362 | 4.3 | 1.51633 / 64.15 | element 15 |
| 29 | -19.4015 | 0.1 | air |  |
| 30 | 21.4312 | 3.1 | 1.51633 / 64.15 | element 16 |
| 31 | 122.3414 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88 | mm | 0.006 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 22.63 | mm | 0.0905 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88 | mm | 0.0113 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88 | mm | 0.032 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 19.9999),
  `bf_2` (calculated 19.9998), `bf_3` (calculated 20.0004). The patent means something else, or the
  number was misread.
