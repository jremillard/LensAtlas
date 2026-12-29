# Zoom lens, 10 elements, 9.27 to 26.19 mm, f/2

- lens: US4969721A/embodiment-2
- source: US4969721A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 26.19
- f_number: 2
- half_field_deg: 24.35 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 9.27 to 26.19 mm at f/2, with a half field of 24.35 to
9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 2 | 24.35 | 0.6 | 0.8 | 14.209 | 0.575383 |
| 2 | 15.58 | 2 | not given | 7.625 | 1.481 | 6.503 | 0.575511 |
| 3 | 26.19 | 2 | 9.1 | 13.509 | 0.8 | 1.3 | 0.575261 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.9333 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 16.573 | 0.7 | air |  |
| 3 | 18.0721 | 6.5 | 1.6968 / 55.52 | element 2 |
| 4 | -2286.1934 | d4 | air |  |
| 5 | 70.3935 | 0.9 | 1.834 / 37.16 | element 3 |
| 6 | 9.2358 | 2.9 | air |  |
| 7 | -16.7332 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 15 | 1.6 | 1.69895 / 30.12 | element 5 |
| 9 | 39.5957 | d9 | air |  |
| 10 | 27.6482 | 2.1 | 1.84666 / 23.78 | element 6 |
| 11 | -62.4928 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 14.5675 | 6.4043 | 1.8061 / 40.95 | element 7 |
| 14 | -50.1841 | 0.75 | air |  |
| 15 | -15.0522 | 2.6651 | 1.84666 / 23.78 | element 8 |
| 16 | 17.2822 | 1.3423 | air |  |
| 17 | 56.1518 | 3.6 | 1.6968 / 55.52 | element 9 |
| 18 | -14.5156 | 0.15 | air |  |
| 19 | 24.798 | 2.9 | 1.6968 / 55.52 | element 10 |
| 20 | -46.2758 | 4.1 | air |  |
| 21 | infinity | 10.1 | 1.51633 / 64.15 |  |
| 22 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 23 | infinity | 1.21 | air |  |
| 24 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 15.58 | mm | 0.0623 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.105 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 15.3479). The
  printed middle focal length is the geometric mean of the two others, not that of the printed
  spaces.
