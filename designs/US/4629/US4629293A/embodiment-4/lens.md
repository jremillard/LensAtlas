# Zoom lens, 16 elements, 8 to 64 mm

- lens: US4629293A/embodiment-4
- source: US4629293A
- example: Embodiment 4, in text.md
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
| 1 | 8 | not given | not given | 1.001 | 26.7092 | 4.1308 | 19.999203 |
| 2 | 22.63 | not given | not given | 17.792 | 7.483 | 6.565 | 20.000577 |
| 3 | 64 | not given | not given | 26.914 | 3.214 | 1.716 | 19.993618 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.2998 | 1.87 | 1.78472 / 25.71 | element 1 |
| 2 | 38.1383 | 13.8 | 1.62299 / 58.14 | element 2 |
| 3 | -380.4945 | 0.15 | air |  |
| 4 | 39.2209 | 8.2 | 1.6583 / 57.33 | element 3 |
| 5 | 168.6431 | d5 | air |  |
| 6 | 195.2821 | 0.9 | 1.7725 / 49.66 | element 4 |
| 7 | 13.5082 | 5 | air |  |
| 8 | -22.5191 | 1 | 1.72 / 50.25 | element 5 |
| 9 | 13.8588 | 3.8 | 1.80518 / 25.43 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | -22.1011 | 1 | 1.6968 / 55.52 | element 7 |
| 12 | -505.3584 | d12 | air |  |
| 13 | -83.2775 | 3.1 | 1.51742 / 52.41 | element 8 |
| 14 | -21.8645 | 0.15 | air |  |
| 15 | 78.1851 | 3.4 | 1.51742 / 52.41 | element 9 |
| 16 | -45.6704 | 5 | air |  |
| 17 | infinity | 1.6 | air | stop |
| 18 | 36.8992 | 3.4 | 1.56883 / 56.34 | element 10 |
| 19 | -130.9824 | 2.3 | air |  |
| 20 | -23.0307 | 1.2 | 1.8061 / 40.95 | element 11 |
| 21 | -48.7407 | 7.7297 | air |  |
| 22 | 40.0123 | 4.2488 | 1.62041 / 60.27 | element 12 |
| 23 | -44.8822 | 0.995 | air |  |
| 24 | -59.3863 | 2.0835 | 1.80518 / 25.43 | element 13 |
| 25 | 25.883 | 2.4035 | air |  |
| 26 | infinity | 2.8021 | 1.51633 / 64.15 | element 14 |
| 27 | -37.2847 | 0.1513 | air |  |
| 28 | 138.5316 | 3.95 | 1.62041 / 60.27 | element 15 |
| 29 | -27.879 | 0.1543 | air |  |
| 30 | 22.8642 | 2.7749 | 1.51633 / 64.15 | element 16 |
| 31 | 59.6479 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 22.63 | mm | 0.0905 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88 | mm | 0.0113 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88 | mm | 0.032 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 19.9992),
  `bf_2` (calculated 20.0006), `bf_3` (calculated 19.9936). The patent means something else, or the
  number was misread.
