# Zoom lens, 10 elements, 6.18 to 34.919 mm, f/2 to 3.5

- lens: US5119237A/embodiment-11
- source: US5119237A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 10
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

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements with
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d16 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 2 | 25.1 | 1 | 17.728 | 11.577 | 1 | 1.560296 |
| 2 | 14.69 | not given | not given | 11.157 | 7.571 | 7.595 | 4.982 | 1.560261 |
| 3 | 34.919 | 3.5 | 4.7 | 17.728 | 1 | 1.522 | 11.055 | 1.560188 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.2617 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 18.0644 | 0.06 | air |  |
| 3 | 18.3653 | 3.9 | 1.72916 / 54.68 | element 2 |
| 4 | 173.3607 | d4 | air |  |
| 5 | 77.0905 | 0.9 | 1.834 / 37.16 | element 3 |
| 6 | 8.3774 | 2.72 | air |  |
| 7 | -11.5608 | 0.8 | 1.66446 / 35.81 | element 4 |
| 8 | 11.5608 | 3.2 | 1.84666 / 23.78 | element 5 |
| 9 | -22.8295 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 16.4545 | 2.7 | 1.6968 / 55.52 | element 6 |
| 12 | -35.2236 | 0.15 | air |  |
| 13 | 16.4424 | 2.8 | 1.60311 / 60.7 | element 7 |
| 14 | -28.3114 | 0.19 | air |  |
| 15 | -19.8134 | 6 | 1.80518 / 25.43 | element 8 |
| 16 | 18.9085 | d16 | air |  |
| 17 | 10.453 | 1 | 1.80518 / 25.43 | element 9 |
| 18 | 6.6401 | 0.55 | air |  |
| 19 | 10.2529 | 2.4 | 1.7495 / 35.27 | element 10 |
| 20 | -80.9966 | 2 | air |  |
| 21 | infinity | 3.5 | 1.54771 / 62.83 |  |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 14.69 | mm | 0.0588 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 34.919 | mm | 0.14 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 14.5473). The
  printed middle focal length is the geometric mean of the two others, not that of the printed
  spaces.
