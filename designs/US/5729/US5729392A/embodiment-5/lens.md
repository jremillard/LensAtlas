# Zoom lens, embodiment 5

- lens: US5729392A/embodiment-5
- source: US5729392A
- example: Embodiment 5 in text.md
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
| 1 | 28.8 | 30.9 | 7.5849 | 7.9909 |
| 2 | 58.206 | 16.5 | 2.1 | 35.522 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.24585 | 1.6 | 1.61293 / 36.96 | element 1 |
| 2 | 35.22768 | 0.6728 | air |  |
| 3 | -13.00177 | 1.4684 | 1.8061 / 40.73 | element 2 |
| 4 | 11.32046 | 4 | 1.48749 / 70.44 | element 3 |
| 5 | -11.86918 | 0.8588 | air |  |
| 6 | 26.95237 | 1.85 | 1.58913 / 61.25 | element 4 |
| 7 | -16.97195 | 1.2 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -25.12827 | 2.1 | 1.8061 / 33.27 | element 5 |
| 10 | -12.19576 | 1.4708 | air |  |
| 11 | -11.97528 | 0.88 | 1.7859 / 43.93 | element 6 |
| 12 | -106.9422 | 2.8122 | air |  |
| 13 | -9.29281 | 0.88 | 1.7433 / 49.22 | element 7 |
| 14 | -17.6334 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.9909 | mm | 0.1728 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 58.206 | mm | 0.233 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 35.522 | mm | 0.349236 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
