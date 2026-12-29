# Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4

- lens: US4504124A/embodiment-3
- source: US4504124A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 101.35
- f_number: 4
- half_field_deg: 32 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 36.22 to 101.35 mm at f/4, with a half field of 32 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.22 | 4 | 32 | 0.63 | 15.2 | 10.43 | 49.64535 |
| 2 | 60.588 | 4 | not given | 12.09 | 8.02 | 6.84 | 60.334074 |
| 3 | 101.35 | 4 | 12 | 20.78 | 1.64 | 3.39 | 73.069022 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 645.4805 | 2.5 | 1.7552 / 27.51 | element 1 |
| 2 | 54.0001 | 1.5 | air |  |
| 3 | 70.5815 | 7.8 | 1.6935 / 53.23 | element 2 |
| 4 | -414.7811 | 0.1 | air |  |
| 5 | 42.9212 | 5 | 1.58913 / 60.97 | element 3 |
| 6 | -1198.55 | d6 | air |  |
| 7 | 82.7804 | 1.5 | 1.7725 / 49.66 | element 4 |
| 8 | 16.734 | 2.3 | air |  |
| 9 | 21.1341 | 3.5 | 1.76182 / 26.55 | element 5 |
| 10 | -209.2856 | 1.2 | 1.7859 / 44.18 | element 6 |
| 11 | 31.259 | 2.5 | air |  |
| 12 | -39.856 | 1.2 | 1.6935 / 50.81 | element 7 |
| 13 | 14.6466 | 3.5 | 1.834 / 37.16 | element 8 |
| 14 | 47.9734 | d14 | air |  |
| 15 | 28.0985 | 4 | 1.62299 / 58.14 | element 9 |
| 16 | -64.5269 | 0.11 | air |  |
| 17 | 79.5342 | 3 | 1.6968 / 55.52 | element 10 |
| 18 | -168.8284 | 0.8 | air |  |
| 19 | -32.9358 | 1.2 | 1.78472 / 25.71 | element 11 |
| 20 | 730.1423 | d20 | air |  |
| 21 | 41.1027 | 3 | 1.6968 / 55.52 | element 12 |
| 22 | -35.0672 | 3.3 | air |  |
| 23 | -21.6397 | 1.2 | 1.8061 / 40.95 | element 13 |
| 24 | 50.4233 | 1.9 | air |  |
| 25 | -149.3446 | 3 | 1.6968 / 55.52 | element 14 |
| 26 | -26.9313 | 0.1 | air |  |
| 27 | -253.6552 | 2.7 | 1.6968 / 55.52 | element 15 |
| 28 | -51.5888 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 60.588 | mm | 0.242 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.35 | mm | 0.405 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the text gives F/4 for the lenses of this invention, not for this table alone.
- Field: the text gives full angles of 64 to 24 degrees for the zoom range of the lenses of this
  invention, not for this table alone.
- Stop: the text says that it is just in front of the third lens group. Its distance is not printed.
