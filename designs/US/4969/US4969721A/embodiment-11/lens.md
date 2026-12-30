# Zoom lens, 11 elements, 9.27024 to 26.18923 mm, f/2.7

- lens: US4969721A/embodiment-11
- source: US4969721A
- example: Embodiment 11 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27024 to 26.18923
- f_number: 2.7
- half_field_deg: 24.4 to 9.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 9.27024 to 26.18923 mm at f/2.7, with a half field of
24.4 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d6 | d12 | d14 | d30 |
|---|---|---|---|---|---|---|
| 1 | 9.27024 | 24.4 | 1 | 1.5 | 13.563 | 0.1250346 |
| 2 | 15.50218 | not given | 7.934 | 2.9 | 5.229 | 0.1250248 |
| 3 | 26.18923 | 9.1 | 13.263 | 1.5 | 1.3 | 0.1251007 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.7724 | 1.6 | 1.80518 / 25.43 | element 1 |
| 2 | 30.0613 | 0.77 | air |  |
| 3 | 43.9272 | 3.13 | 1.60311 / 60.7 | element 2 |
| 4 | -333.8261 | 0.15 | air |  |
| 5 | 20.038 | 3.93 | 1.60311 / 60.7 | element 3 |
| 6 | 118.3378 | d6 | air |  |
| 7 | 78.8559 | 0.9 | 1.8061 / 40.95 | element 4 |
| 8 | 8.5856 | 2.24 | air |  |
| 9 | -14.7838 | 0.9 | 1.60311 / 60.7 | element 5 |
| 10 | 14.7838 | 0.9 | air |  |
| 11 | 16.4818 | 1.95 | 1.80518 / 25.43 | element 6 |
| 12 | 69.15 | d12 | air |  |
| 13 | 60.14 | 1.6 | 1.80518 / 25.43 | element 7 |
| 14 | -76.2375 | d14 | air |  |
| 15 | infinity | 1.6 | air | stop |
| 16 | 14.7665 | 2.8 | 1.66998 / 39.27 | element 8 |
| 17 | -24.7859 | 0.24 | air |  |
| 18 | -15.4459 | 6 | 1.80518 / 25.43 | element 9 |
| 19 | 18.534 | 0.48 | air |  |
| 20 | 57.7994 | 3 | 1.60311 / 60.7 | element 10 |
| 21 | -15.8058 | 0.15 | air |  |
| 22 | 23.1503 | 2.8 | 1.60311 / 60.7 | element 11 |
| 23 | -33.8397 | 13.1 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.15 | filter or cover plate |
| 25 | infinity | 4.8 | 1.54771 / 62.83 | filter or cover plate |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 0.7 | 1.51633 / 64.15 | filter or cover plate |
| 28 | infinity | 0.31 | air |  |
| 29 | infinity | 0.6 | 1.48749 / 70.2 | filter or cover plate |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27024 | mm | 0.0371 | printed | Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 15.50218 | mm | 0.062 | printed | Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 26.18923 | mm | 0.105 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of element 10 is missing in the text. Its Abbe number is that of the neighbouring glass
  with 1.60311, and with it all three printed focal lengths follow within 0.002 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
