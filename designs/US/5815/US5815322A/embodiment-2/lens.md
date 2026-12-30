# Zoom lens, 16 elements, 12 to 234 mm, f/1.6 to 2.8

- lens: US5815322A/embodiment-2
- source: US5815322A
- example: Second Embodiment in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 234
- f_number: 1.6 to 2.8
- half_field_deg: 19.5 to 1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system having high
zoom ratio". It has 16 elements with spherical surfaces only. The focal length is 12 to 234 mm at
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
| 1 | 12 | 1.6 | 19.5 | 2 | 62.32 | 42.89 | 0 |
| 2 | 54 | 1.6 | 4.2 | 62.15 | 4.84 | 40.23 | 0 |
| 3 | 234 | 2.8 | 1 | 83.22 | 21.55 | 2.44 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.327 | 2.8 | 1.7847 / 26.3 | element 1 |
| 2 | 86 | 14.4 | 1.618 / 63.4 | element 2 |
| 3 | -704 | 0.2 | air |  |
| 4 | 93.5 | 8 | 1.497 / 81.6 | element 3 |
| 5 | 249.207 | d5 | air |  |
| 6 | 275 | 1.9 | 1.618 / 63.4 | element 4 |
| 7 | 50.165 | 4.8 | air |  |
| 8 | -5402.519 | 6.2 | 1.84666 / 23.8 | element 5 |
| 9 | -86 | 1.9 | 1.762 / 40.1 | element 6 |
| 10 | -160 | 1.9 | air |  |
| 11 | -64.907 | 1.6 | 1.72916 / 54.7 | element 7 |
| 12 | 96.2 | d12 | air |  |
| 13 | -69.12 | 1.6 | 1.61772 / 49.8 | element 8 |
| 14 | 17.38 | 2.9 | 1.80518 / 25.4 | element 9 |
| 15 | 35.2 | d15 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 | cover plate |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 3 | air | stop |
| 19 | 121.5 | 3.5 | 1.804 / 46.6 | element 10 |
| 20 | -121.5 | 0.1 | air |  |
| 21 | 98.849 | 3.5 | 1.6968 / 55.5 | element 11 |
| 22 | -2100 | 0.1 | air |  |
| 23 | 54.344 | 7 | 1.48749 / 70.2 | element 12 |
| 24 | -54.344 | 1.4 | 1.80518 / 25.4 | element 13 |
| 25 | 167.164 | 0.1 | air |  |
| 26 | 26.041 | 4.7 | 1.497 / 81.6 | element 14 |
| 27 | 57.091 | 13.2 | air |  |
| 28 | 21.5 | 2.4 | 1.7495 / 35.3 | element 15 |
| 29 | 13.9 | 10.4 | air |  |
| 30 | 27.682 | 3.7 | 1.51633 / 64.1 | element 16 |
| 31 | -84 | 17.13 | air |  |
| 32 | infinity | 3.5 | 1.51633 / 64.1 | cover plate |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.048 | printed | Second Embodiment in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | Second Embodiment in text.md |
| f_3 | focal length | position 3 | 234 | mm | 0.936 | printed | Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 18 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
