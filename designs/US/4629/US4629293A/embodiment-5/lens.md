# Zoom lens, 15 elements, 8 to 64 mm

- lens: US4629293A/embodiment-5
- source: US4629293A
- example: Embodiment 5, in text.md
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
| 1 | 8 | not given | not given | 2.7425 | 30.7735 | 1.3562 | 20.000135 |
| 2 | 22.63 | not given | not given | 20.171 | 9.034 | 5.667 | 20.000144 |
| 3 | 64 | not given | not given | 29.717 | 3.799 | 1.357 | 19.999656 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.6128 | 1.87 | 1.80518 / 25.43 | element 1 |
| 2 | 43.6256 | 12.7 | 1.617 / 62.79 | element 2 |
| 3 | -330.9077 | 0.15 | air |  |
| 4 | 37.4317 | 7.1 | 1.617 / 62.79 | element 3 |
| 5 | 103.1788 | d5 | air |  |
| 6 | 97.954 | 0.7 | 1.6516 / 58.67 | element 4 |
| 7 | 12.8674 | 5.5 | air |  |
| 8 | -22.9442 | 0.7 | 1.62041 / 60.27 | element 5 |
| 9 | 14.4737 | 2.7 | 1.78472 / 25.71 | element 6 |
| 10 | 37.168 | d10 | air |  |
| 11 | -14.3232 | 1.2 | 1.6968 / 55.52 | element 7 |
| 12 | -29.5067 | d12 | air |  |
| 13 | -91.9797 | 3.2 | 1.54814 / 45.78 | element 8 |
| 14 | -21.7629 | 0.1 | air |  |
| 15 | 60.5159 | 3.2 | 1.54814 / 45.78 | element 9 |
| 16 | -49.6982 | 5 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 59.0473 | 3.4 | 1.51112 / 60.48 | element 10 |
| 19 | -128.2891 | 2.3 | air |  |
| 20 | -20.0949 | 2 | 1.80518 / 25.43 | element 11 |
| 21 | -47.3582 | 0.1 | air |  |
| 22 | 64.5174 | 3 | 1.51633 / 64.15 | element 12 |
| 23 | -43.1117 | 2.69 | air |  |
| 24 | 49.3303 | 2.33 | 1.80518 / 25.43 | element 13 |
| 25 | 17.6141 | 4 | air |  |
| 26 | 79.8356 | 4.7 | 1.48749 / 70.15 | element 14 |
| 27 | -32.9791 | 0.1 | air |  |
| 28 | 21.3622 | 5.1 | 1.48749 / 70.15 | element 15 |
| 29 | -34.3817 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 22.63 | mm | 0.0905 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88 | mm | 0.0113 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88 | mm | 0.032 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 20.0001),
  `bf_2` (calculated 20.0001), `bf_3` (calculated 19.9997). The patent means something else, or the
  number was misread.
