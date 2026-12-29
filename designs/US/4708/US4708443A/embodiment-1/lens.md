# Zoom lens, 15 elements, 36 to 130 mm, f/3.5 to 4.68

- lens: US4708443A/embodiment-1
- source: US4708443A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 130
- f_number: 3.5 to 4.68
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 36 to 130 mm at f/3.5 to 4.68. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | not given | 1.5 | 19.71 | 8.99 | 46.44537 |
| 2 | 85 | not given | not given | 17.51 | 7.18 | 2.79 | 65.026048 |
| 3 | 130 | 4.68 | not given | 23.8 | 0.8 | 1.65 | 72.494403 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.922 | 2.3 | 1.80518 / 25.43 | element 1 |
| 2 | 45.37 | 7.1 | 1.54771 / 62.83 | element 2 |
| 3 | -519.023 | 0.1 | air |  |
| 4 | 46.231 | 4.7 | 1.788 / 47.38 | element 3 |
| 5 | 310.015 | d5 | air |  |
| 6 | -900.82 | 1.1 | 1.72916 / 54.68 | element 4 |
| 7 | 17.642 | 4.83 | air |  |
| 8 | -244.775 | 1.1 | 1.7725 / 49.66 | element 5 |
| 9 | 28.059 | 3.26 | 1.80518 / 25.43 | element 6 |
| 10 | 453.841 | 1.53 | air |  |
| 11 | -44.106 | 1 | 1.72916 / 54.68 | element 7 |
| 12 | 221.444 | 0.1 | air |  |
| 13 | 36.576 | 1.89 | 1.84666 / 23.78 | element 8 |
| 14 | 69.426 | d14 | air |  |
| 15 | 37.302 | 4.3 | 1.55963 / 61.17 | element 9 |
| 16 | -45.003 | 0.1 | air |  |
| 17 | 41.356 | 3.01 | 1.53172 / 48.9 | element 10 |
| 18 | -212.454 | 2.31 | air |  |
| 19 | -37.076 | 1.39 | 1.80518 / 25.43 | element 11 |
| 20 | 778.464 | d20 | air |  |
| 21 | 39.78 | 8.21 | 1.55963 / 61.17 | element 12 |
| 22 | -36.597 | 5.06 | air |  |
| 23 | -24.314 | 1 | 1.8044 / 39.58 | element 13 |
| 24 | 41.654 | 2.4 | air |  |
| 25 | -114.304 | 3.46 | 1.57501 / 41.49 | element 14 |
| 26 | -28.059 | 0.1 | air |  |
| 27 | 63.478 | 3.68 | 1.51633 / 64.15 | element 15 |
| 28 | -69.694 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 85 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the second lens group.
- Aperture: the text gives F/3.5, and F/4.68 at the long end, for the lenses of this invention
  together. For the field it says only: more than 60 degrees at the wide and less than 19 degrees at
  the long end.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 130.654). The
  patent means something else, or the number was misread.
