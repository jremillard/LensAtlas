# Zoom lens, 13 elements, 9.222 to 71.4521 mm, f/2

- lens: US5870231A/embodiment-3
- source: US5870231A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.222 to 71.4521
- f_number: 2
- half_field_deg: 24.77 to 3.22
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 9.222 to 71.4521 mm at f/2, with a half field of 24.77
to 3.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 9.222 | 2 | 24.77 | 1.5 | 37.6773 | 5.2629 | 4.740373 |
| 2 | 25.4651 | 2 | 9.145 | 23.1074 | 16.0684 | 1.768 | 8.235153 |
| 3 | 71.4521 | 2 | 3.22 | 37.6773 | 1.5 | 5.0442 | 4.951865 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.2473 | 2 | 1.81264 / 25.43 | element 1 |
| 2 | 45.4905 | 7.2894 | 1.57098 / 71.3 | element 2 |
| 3 | -2463.4144 | 0.1 | air |  |
| 4 | 36.7241 | 5.1376 | 1.57098 / 71.3 | element 3 |
| 5 | 86.3143 | d5 | air |  |
| 6 | 104.0007 | 1.2 | 1.62033 / 63.38 | element 4 |
| 7 | 10.2555 | 5.4554 | air |  |
| 8 | -23.9557 | 1.2 | 1.58566 / 46.33 | element 5 |
| 9 | 37.197 | 0.15 | air |  |
| 10 | 21.9251 | 4.4365 | 1.84281 / 21 | element 6 |
| 11 | 98.0712 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 41.5756 | 10.0004 | 1.4572 / 90.31 | element 7 |
| 14 | -14.411 | 1.4264 | air |  |
| 15 | -12.5427 | 1.5 | 1.68948 / 44 | element 8 |
| 16 | -76.0016 | 1.1979 | air |  |
| 17 | 30.6349 | 8.0033 | 1.49845 / 81.61 | element 9 |
| 18 | -37.393 | d18 | air |  |
| 19 | 39.4855 | 5.5018 | 1.57098 / 71.3 | element 10 |
| 20 | -30.4322 | 5.9407 | air |  |
| 21 | -15.23 | 1.2 | 1.68301 / 28.52 | element 11 |
| 22 | -28.1317 | 0.9736 | air |  |
| 23 | 24.3513 | 5.8476 | 1.57098 / 71.3 | element 12 |
| 24 | 42.3088 | 2 | air |  |
| 25 | infinity | 5 | 1.51825 / 64.15 | element 13 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.222 | mm | 0.0369 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 25.4651 | mm | 0.102 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 71.4521 | mm | 0.286 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are those of known glasses at the e line (546.1 nm), so the table is for this line,
  although the patent does not say so.
- The table was read by an AI from the text of the patent and traced before it was taken.
