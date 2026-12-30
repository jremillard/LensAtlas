# Zoom lens, 16 elements, 1 to 11.41 mm, f/1.4 to 2

- lens: US4687303A/table-1
- source: US4687303A
- example: TABLE 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.41
- f_number: 1.4 to 2
- half_field_deg: 28.2 to 2.69
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 1 to 11.41 mm at f/1.4 to 2, with a half field of 28.2
to 2.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 28.2 | 0.111 | 4.199 | 0.365 | 1.580326 |
| 2 | 3.446 | not given | not given | 2.639 | 1.707 | 1.351 | 1.581275 |
| 3 | 11.41 | 2 | 2.69 | 4.469 | 0.087 | 2.065 | 1.575471 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.02 | 0.28 | 1.80518 / 25.4 | element 1 |
| 2 | 5.86 | 1.09 | 1.60311 / 60.7 | element 2 |
| 3 | -13.48 | 0.01 | air |  |
| 4 | 4.8 | 0.62 | 1.60311 / 60.7 | element 3 |
| 5 | 9.74 | d5 | air |  |
| 6 | 121.15 | 0.11 | 1.7725 / 49.6 | element 4 |
| 7 | 1.85 | 0.49 | air |  |
| 8 | -2.1 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 2.6 | 0.43 | 1.84666 / 23.9 | element 6 |
| 10 | -27.62 | d10 | air |  |
| 11 | 60.69 | 0.24 | 1.69895 / 30.1 | element 7 |
| 12 | -6.12 | 0.01 | air |  |
| 13 | 11.65 | 0.32 | 1.7725 / 49.6 | element 8 |
| 14 | -7.82 | 0.01 | air |  |
| 15 | 4.21 | 0.49 | 1.6516 / 58.6 | element 9 |
| 16 | -3.46 | 0.15 | 1.84666 / 23.9 | element 10 |
| 17 | -12.58 | d17 | air |  |
| 18 | infinity | 0.24 | air | stop |
| 19 | -2.07 | 0.13 | 1.8061 / 40.9 | element 11 |
| 20 | 17.7 | 0.39 | air |  |
| 21 | 6.49 | 0.43 | 1.60311 / 60.7 | element 12 |
| 22 | -2.29 | 0.15 | air |  |
| 23 | -43.98 | 0.12 | 1.80518 / 25.4 | element 13 |
| 24 | 1.52 | 0.29 | air |  |
| 25 | -3.93 | 0.1 | 1.53256 / 45.9 | element 14 |
| 26 | 1.94 | 0.39 | 1.6393 / 44.9 | element 15 |
| 27 | -2.57 | 0.01 | air |  |
| 28 | 2.82 | 0.34 | 1.60311 / 60.7 | element 16 |
| 29 | -2.98 | 0.2 | air |  |
| 30 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 3.446 | mm | 0.008 | printed | TABLE 1 in text.md |
| f_3 | focal length | position 3 | 11.41 | mm | 0.008 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
