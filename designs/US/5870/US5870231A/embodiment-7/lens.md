# Zoom lens, 13 elements, 9.279 to 71.8725 mm, f/2

- lens: US5870231A/embodiment-7
- source: US5870231A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.279 to 71.8725
- f_number: 2
- half_field_deg: 24.66 to 3.185
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 9.279 to 71.8725 mm at f/2, with a half field of 24.66
to 3.185 degrees. The table gives 3 positions.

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
| 1 | 9.279 | 2 | 24.66 | 1.5 | 39.8492 | 8.1966 | 6.075007 |
| 2 | 25.4666 | 2 | 9.105 | 23.3128 | 18.0317 | 5.1359 | 9.1425 |
| 3 | 71.8725 | 2 | 3.185 | 39.8492 | 1.5 | 8.1493 | 6.220658 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.5864 | 2 | 1.81264 / 25.43 | element 1 |
| 2 | 46.7543 | 6.873 | 1.57098 / 71.3 | element 2 |
| 3 | 4370.828 | 0.1 | air |  |
| 4 | 38.394 | 4.924 | 1.57098 / 71.3 | element 3 |
| 5 | 91.3196 | d5 | air |  |
| 6 | 102.2782 | 1.2 | 1.60548 / 60.7 | element 4 |
| 7 | 11.0306 | 6.2361 | air |  |
| 8 | -25.0051 | 1.2 | 1.60548 / 60.7 | element 5 |
| 9 | 66.222 | 0.15 | air |  |
| 10 | 24.787 | 2.4995 | 1.84281 / 21 | element 6 |
| 11 | 69.3809 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 108.1566 | 2.5 | 1.6052 / 65.48 | element 7 |
| 14 | -39.08 | 4.208 | air |  |
| 15 | 16.9122 | 2.4997 | 1.6052 / 65.48 | element 8 |
| 16 | -952.9516 | 1.0964 | air |  |
| 17 | -38.4452 | 1 | 1.85649 / 32.28 | element 9 |
| 18 | 37.0738 | d18 | air |  |
| 19 | 50.7917 | 6.5 | 1.6052 / 65.48 | element 10 |
| 20 | -23.3362 | 0.1493 | air |  |
| 21 | 21.3274 | 6.5 | 1.6052 / 65.48 | element 11 |
| 22 | -317.4555 | 1.17 | air |  |
| 23 | -22.2303 | 1.5 | 1.67158 / 33.04 | element 12 |
| 24 | 112.3342 | 2 | air |  |
| 25 | infinity | 5 | 1.51825 / 64.15 | element 13 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.279 | mm | 0.0371 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 25.4666 | mm | 0.102 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 71.8725 | mm | 0.287 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius behind r17 is printed as "r13 = 37.0738"; it is r18.
- The indices are those of known glasses at the e line (546.1 nm), so the table is for this line,
  although the patent does not say so.
- The table was read by an AI from the text of the patent and traced before it was taken.
