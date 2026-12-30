# Zoom lens, embodiment 3

- lens: US5729392A/embodiment-3
- source: US5729392A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.8 to 58.206
- half_field_deg: 30.9 to 16.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
7 elements with spherical surfaces only. The focal length is 28.8 to 58.206 mm, with a half field of
30.9 to 16.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | d8 | d14 |
|---|---|---|---|---|
| 1 | 28.8 | 30.9 | 7.664 | 8.2909 |
| 2 | 58.206 | 16.5 | 2.1 | 35.9094 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.50402 | 1.6 | 1.59551 / 39.22 | element 1 |
| 2 | 39.47031 | 0.6728 | air |  |
| 3 | -12.54398 | 1.8953 | 1.7995 / 42.34 | element 2 |
| 4 | 11.74414 | 4 | 1.497 / 81.61 | element 3 |
| 5 | -11.74414 | 0.4319 | air |  |
| 6 | 26.35391 | 1.85 | 1.56883 / 56.04 | element 4 |
| 7 | -17.31383 | 1.2 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -30.14944 | 2.1 | 1.8061 / 33.27 | element 5 |
| 10 | -12.55929 | 1.2939 | air |  |
| 11 | -12.55929 | 0.84 | 1.7995 / 42.34 | element 6 |
| 12 | -127.16002 | 2.664 | air |  |
| 13 | -9.48691 | 0.93 | 1.72 / 50.34 | element 7 |
| 14 | -20.94965 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.2909 | mm | 0.1728 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 58.206 | mm | 0.233 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 35.9094 | mm | 0.349236 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
