# Zoom lens, 15 elements, 36.235 to 101.295 mm, f/4.1

- lens: US4506958A/embodiment-1
- source: US4506958A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.235 to 101.295
- f_number: 4.1
- half_field_deg: 31 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 15
elements with spherical surfaces only. The focal length is 36.235 to 101.295 mm at f/4.1, with a
half field of 31 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d13 | d14 | d28 | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 36.235 | 4.1 | 0.764 | 7.673 | 10.418 | 43.33117 | 31 |
| 2 | 60.401 | 4.1 | 9.901 | 2.376 | 7.184 | 51.85278 | not given |
| 3 | 101.295 | 4.1 | 17.377 | 0.548 | 0.293 | 60.5765 | 12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.988 | 2.5 | 1.80518 / 25.43 | element 1 |
| 2 | 53.184 | 9 | 1.51633 / 64.15 | element 2 |
| 3 | -104.043 | 0.1 | air |  |
| 4 | 30.479 | 4.8 | 1.6516 / 58.67 | element 3 |
| 5 | 56.486 | d5 | air |  |
| 6 | 52.644 | 1.5 | 1.7725 / 49.66 | element 4 |
| 7 | 16.297 | 3.2 | air |  |
| 8 | 152.848 | 3 | 1.72825 / 28.46 | element 5 |
| 9 | -40.125 | 1 | 1.72 / 50.25 | element 6 |
| 10 | 76.052 | 2.8 | air |  |
| 11 | -17.423 | 1 | 1.66671 / 57.33 | element 7 |
| 12 | 27.345 | 3.2 | 1.834 / 37.16 | element 8 |
| 13 | -55.989 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 31.182 | 5.14 | 1.48749 / 70.15 | element 9 |
| 16 | -80.213 | 2 | air |  |
| 17 | 957.849 | 3.3 | 1.48749 / 70.15 | element 10 |
| 18 | -61.412 | 0.11 | air |  |
| 19 | 100.245 | 3 | 1.617 / 62.79 | element 11 |
| 20 | -131.354 | 4.25 | air |  |
| 21 | -22.878 | 2 | 1.84666 / 23.88 | element 12 |
| 22 | -35.645 | 0.2 | air |  |
| 23 | 68.089 | 8.05 | 1.80518 / 25.43 | element 13 |
| 24 | 30.546 | 3.47 | air |  |
| 25 | 15585.232 | 4 | 1.61921 / 60.27 | element 14 |
| 26 | -45.091 | 0.11 | air |  |
| 27 | 51.892 | 5.08 | 1.5596 / 58.63 | element 15 |
| 28 | 133.727 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.235 | mm | 0.145 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.295 | mm | 0.405 | printed | Embodiment 1 in text.md |
| f_g1 | focal length of group 1 |  | 62.433 | mm | 0.25 | printed | Embodiment 1 in text.md |
| f_g2 | focal length of group 2 |  | -17.786 | mm | 0.0711 | printed | Embodiment 1 in text.md |
| f_g3 | focal length of group 3 |  | 32.417 | mm | 0.13 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half fields are half of the printed full angles of about 62 and 24 degrees for the whole zoom
  range. The text says that these focal lengths are for 35 mm film.
- The table was read by an AI from the text of the patent and traced before it was taken.
