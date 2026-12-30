# Zoom lens, 16 elements, 12.01 to 234 mm, f/1.6 to 2.8

- lens: US5815322A/embodiment-3
- source: US5815322A
- example: Third Embodiment in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.01 to 234
- f_number: 1.6 to 2.8
- half_field_deg: 19.5 to 1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system having high
zoom ratio". It has 16 elements with spherical surfaces only. The focal length is 12.01 to 234 mm at
f/1.6 to 2.8, with a half field of 19.5 to 1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 12.01 | 1.6 | 19.5 | 2 | 63.4 | 35.22 | 0 |
| 2 | 54 | 1.6 | 4.2 | 59.34 | 6.16 | 35.12 | 0 |
| 3 | 234 | 2.8 | 1 | 80.9 | 17.29 | 2.44 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.258 | 2.8 | 1.7847 / 26.1 | element 1 |
| 2 | 84.538 | 14.41 | 1.618 / 63.4 | element 2 |
| 3 | -644.58 | 0.19 | air |  |
| 4 | 92.764 | 8 | 1.497 / 81.6 | element 3 |
| 5 | 264.927 | d5 | air |  |
| 6 | 159.493 | 1.89 | 1.618 / 63.4 | element 4 |
| 7 | 48.238 | 5.9 | air |  |
| 8 | -354.221 | 6.26 | 1.84666 / 23.8 | element 5 |
| 9 | -48.062 | 1.99 | 1.79453 / 40.5 | element 6 |
| 10 | -924.54 | 3.38 | air |  |
| 11 | -55.348 | 1.6 | 1.72916 / 54.7 | element 7 |
| 12 | 186.546 | d12 | air |  |
| 13 | -71.085 | 1.66 | 1.62 / 49.5 | element 8 |
| 14 | 17.261 | 2.88 | 1.80518 / 25.4 | element 9 |
| 15 | 35.428 | d15 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 | cover plate |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 3 | air | stop |
| 19 | 206.388 | 4.81 | 1.804 / 46.6 | element 10 |
| 20 | -105.253 | 0.1 | air |  |
| 21 | 79.867 | 3.73 | 1.704 / 54.7 | element 11 |
| 22 | 7149.677 | 0.1 | air |  |
| 23 | 54.143 | 7.05 | 1.48749 / 70.2 | element 12 |
| 24 | -51.224 | 1.43 | 1.80518 / 25.4 | element 13 |
| 25 | 194.522 | 0.1 | air |  |
| 26 | 25.511 | 4.5 | 1.497 / 81.6 | element 14 |
| 27 | 62.363 | 14 | air |  |
| 28 | 19.509 | 2.39 | 1.7495 / 35.3 | element 15 |
| 29 | 13.157 | 6.98 | air |  |
| 30 | 35.332 | 3.7 | 1.51633 / 64.1 | element 16 |
| 31 | -78.91 | 19.5 | air |  |
| 32 | infinity | 3.5 | 1.51633 / 64.1 | cover plate |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.01 | mm | 0.048 | printed | Third Embodiment in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | Third Embodiment in text.md |
| f_3 | focal length | position 3 | 234 | mm | 0.936 | printed | Third Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | Third Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | Third Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 18 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
