# Zoom lens, 16 elements, 12.02 to 234 mm, f/1.6 to 2.8

- lens: US5815322A/embodiment-1
- source: US5815322A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.02 to 234
- f_number: 1.6 to 2.8
- half_field_deg: 19.5 to 1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system having high
zoom ratio". It has 16 elements with spherical surfaces only. The focal length is 12.02 to 234 mm at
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
| 1 | 12.02 | 1.6 | 19.5 | 2 | 63.37 | 41.42 | 0 |
| 2 | 54 | 1.6 | 4.2 | 61.62 | 6.01 | 39.17 | 0 |
| 3 | 234 | 2.8 | 1 | 82.76 | 21.54 | 2.5 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.76 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 87.61 | 14.5 | 1.618 / 63.4 | element 2 |
| 3 | -685.601 | 0.2 | air |  |
| 4 | 92.459 | 8 | 1.497 / 81.6 | element 3 |
| 5 | 247.372 | d5 | air |  |
| 6 | 345.6 | 2 | 1.618 / 63.4 | element 4 |
| 7 | 51.954 | 4.8 | air |  |
| 8 | infinity | 6 | 1.84666 / 23.8 | element 5 |
| 9 | -76.291 | 2 | 1.72 / 43.7 | element 6 |
| 10 | -152.991 | 2 | air |  |
| 11 | -65.5 | 1.8 | 1.72916 / 54.7 | element 7 |
| 12 | 82 | d12 | air |  |
| 13 | -68 | 1.6 | 1.61772 / 49.8 | element 8 |
| 14 | 17.416 | 2.9 | 1.80518 / 25.4 | element 9 |
| 15 | 35.459 | d15 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 | cover plate |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 3 | air | stop |
| 19 | 123 | 3.5 | 1.804 / 46.6 | element 10 |
| 20 | -123 | 0.1 | air |  |
| 21 | 99 | 3.3 | 1.6968 / 55.5 | element 11 |
| 22 | -1154.546 | 0.1 | air |  |
| 23 | 61.697 | 7 | 1.48749 / 70.2 | element 12 |
| 24 | -51.212 | 1.5 | 1.80518 / 25.4 | element 13 |
| 25 | 200.755 | 0.1 | air |  |
| 26 | 26.525 | 4.8 | 1.497 / 81.6 | element 14 |
| 27 | 61.254 | 13.3 | air |  |
| 28 | 20.675 | 2.4 | 1.7495 / 35.3 | element 15 |
| 29 | 14 | 11 | air |  |
| 30 | 27.915 | 3.7 | 1.51633 / 64.1 | element 16 |
| 31 | -98.79 | 17.52 | air |  |
| 32 | infinity | 3.5 | 1.51633 / 64.1 | cover plate |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.02 | mm | 0.0481 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 234 | mm | 0.936 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 18 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
