# Zoom lens, 8 elements, 10 to 25 mm, f/2.7

- lens: US4911540A/embodiment-7
- source: US4911540A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 25
- f_number: 2.7
- half_field_deg: 22.9 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 10 to 25 mm at f/2.7, with a half field of 22.9 to 9.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.7 | 22.9 | 0.6 | 3 | 13.992 | 0.203264 |
| 2 | 16 | 2.7 | not given | 8.626 | 3.099 | 5.867 | 0.205002 |
| 3 | 25 | 2.7 | 9.5 | 15.492 | 0.8 | 1.3 | 0.20352 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.8807 | 3.2 | 1.6968 / 55.52 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 79.3576 | 0.9 | 1.6968 / 55.52 | element 2 |
| 4 | 12.9097 | 2 | air |  |
| 5 | -30.3117 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 36.1067 | d6 | air |  |
| 7 | 33.0804 | 1.6 | 1.84666 / 23.78 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 13.3289 | 5 | 1.7725 / 49.66 | element 5 |
| 11 | -17.6804 | 0.25 | air |  |
| 12 | -11.9299 | 1 | 1.78472 / 25.68 | element 6 |
| 13 | 11.9299 | 4.4506 | air |  |
| 14 | 96.9053 | 3.2 | 1.7725 / 49.66 | element 7 |
| 15 | -14.0181 | 0.15 | air |  |
| 16 | 49.3141 | 2.2 | 1.7725 / 49.66 | element 8 |
| 17 | -61.4813 | 4.6 | air |  |
| 18 | infinity | 9.4 | 1.51633 / 64.15 |  |
| 19 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 20 | infinity | 0.9 | air |  |
| 21 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 22 | infinity | 0.31 | air |  |
| 23 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.5 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.5 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 25 | mm | 0.5 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
