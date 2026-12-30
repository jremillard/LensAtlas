# Zoom lens, 14 elements, 13 to 65 mm, f/2

- lens: US5889619A/embodiment-1
- source: US5889619A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13 to 65
- f_number: 2
- half_field_deg: 23.5 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 13 to 65 mm at f/2, with a half field of
23.5 to 4.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 13 | 2 | 23.5 | 1.6 | 59.09 | 2.5 | 0 |
| 2 | 30 | 2 | 10.3 | 34.96 | 20.22 | 8.01 | 0 |
| 3 | 65 | 2 | 4.8 | 54.84 | 2.77 | 5.57 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.499 | 2.8 | 1.8044 / 39.6 | element 1 |
| 2 | 59.726 | 14.12 | 1.48749 / 70.2 | element 2 |
| 3 | -392.313 | 0.15 | air |  |
| 4 | 59.571 | 11.79 | 1.497 / 81.6 | element 3 |
| 5 | 1453.494 | d5 | air |  |
| 6 | 175.832 | 1.8 | 1.804 / 46.6 | element 4 |
| 7 | 18.85 | 8.16 | air |  |
| 8 | -89.265 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 61.283 | 0.7 | air |  |
| 10 | 34.806 | 5 | 1.84666 / 23.9 | element 6 |
| 11 | 312.023 | d11 | air |  |
| 12 | -30.091 | 1.5 | 1.60311 / 60.7 | element 7 |
| 13 | 355.513 | 2.6 | 1.7552 / 27.5 | element 8 |
| 14 | -125.201 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 56.685 | 3.35 | 1.84666 / 23.8 | element 9 |
| 17 | -112.151 | 3.82 | air |  |
| 18 | -34.325 | 1.8 | 1.83481 / 42.7 | element 10 |
| 19 | 33.917 | 1.37 | air |  |
| 20 | 76.252 | 4.07 | 1.60311 / 60.7 | element 11 |
| 21 | -47.887 | 6.93 | air |  |
| 22 | 49.581 | 9.24 | 1.497 / 81.6 | element 12 |
| 23 | -31.487 | 0.1 | air |  |
| 24 | 42.989 | 2 | 1.84666 / 23.8 | element 13 |
| 25 | 21.276 | 1.73 | air |  |
| 26 | 23.986 | 6.6 | 1.62041 / 60.3 | element 14 |
| 27 | -183.162 | 19.55 | air |  |
| 28 | infinity | 30 | 1.60342 / 38 | cover plate |
| 29 | infinity | 16.2 | 1.51633 / 64.1 | cover plate |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.052 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 65 | mm | 0.26 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 15 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
