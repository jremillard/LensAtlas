# Zoom lens, embodiment 4

- lens: US5729392A/embodiment-4
- source: US5729392A
- example: Embodiment 4 in text.md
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
| 1 | 28.8 | 30.9 | 7.7288 | 8.0293 |
| 2 | 58.206 | 16.5 | 2.1 | 35.6636 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.1586 | 1.6 | 1.60342 / 38.01 | element 1 |
| 2 | 35.79931 | 0.6728 | air |  |
| 3 | -12.92341 | 1.4922 | 1.8061 / 40.73 | element 2 |
| 4 | 11.72785 | 4 | 1.48749 / 70.44 | element 3 |
| 5 | -11.72785 | 0.835 | air |  |
| 6 | 28.84426 | 1.85 | 1.60311 / 60.69 | element 4 |
| 7 | -17.65413 | 1.2 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -28.688 | 2.1 | 1.8061 / 33.27 | element 5 |
| 10 | -12.52768 | 1.4139 | air |  |
| 11 | -12.15864 | 0.84 | 1.7859 / 43.93 | element 6 |
| 12 | -138.21939 | 2.6899 | air |  |
| 13 | -9.66387 | 0.93 | 1.788 / 47.49 | element 7 |
| 14 | -18.5197 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.0293 | mm | 0.1728 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 58.206 | mm | 0.233 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 35.6636 | mm | 0.349236 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
