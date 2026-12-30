# Projection zoom lens, 24 to 31 mm, f/1.8, comparative example

- lens: US7173766B2/comparative-example-1
- source: US7173766B2
- example: Comparative example 1, table 5 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens for a projector with reflecting chips and a prism behind the lens. It shows ghosts that
the patent wants to avoid. By Matsushita Electric Industrial Co., Ltd., from the patent "Zoom lens,
image magnification projection system and video projector using the zoom lens and rear projector and
multi-vision system using the video projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 9.2 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: calculated, the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d16 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 23.94 | 1.8 | 27.8 | 4.293 | 9.56 | 2.213 | 1.31 | 12.093 |
| 2 | 30.93 | 1.8 | 22.24 | 2.859 | 0.4289 | 7.3351 | 7.4278 | 11.583 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.987 | 6.5 | 1.8042 / 46.5 | element 1 |
| 2 | 332.503 | 0.2 | air |  |
| 3 | 38.76 | 1.6 | 1.7725 / 49.62 | element 2 |
| 4 | 23.517 | 7 | air |  |
| 5 | 216.726 | 1.5 | 1.60311 / 60.69 | element 3 |
| 6 | 27.66 | 7.7 | air |  |
| 7 | -37.071 | 1.4 | 1.497 / 81.61 | element 4 |
| 8 | 55.411 | d8 | air |  |
| 9 | 103.9 | 5 | 1.835 / 42.98 | element 5 |
| 10 | -85.168 | d10 | air |  |
| 11 | 48.456 | 8.4 | 1.64769 / 33.84 | element 6 |
| 12 | -30.313 | 1 | 1.80518 / 25.46 | cemented, element 7 |
| 13 | -73.216 | 18.4 | air |  |
| 14 | 45.117 | 5 | 1.4565 / 90.27 | element 8 |
| 15 | -28.989 | 1 | 1.58913 / 61.25 | cemented, element 9 |
| 16 | -41.277 | d16 | air |  |
| 17 | -152.991 | 2.2 | 1.71736 / 29.5 | element 10 |
| 18 | 37.555 | 5.5 | air |  |
| 19 | -17.294 | 1 | 1.7552 / 27.53 | element 11 |
| 20 | 52.037 | 9.1 | 1.60311 / 60.69 | cemented, element 12 |
| 21 | -24.466 | 0.2 | air |  |
| 22 | -4576.813 | 5.5 | 1.7725 / 49.62 | element 13 |
| 23 | -60.737 | 0.2 | air |  |
| 24 | 66.106 | 5.7 | 1.60311 / 60.69 | element 14 |
| 25 | 1371.728 | d25 | air |  |
| 26 | 60.992 | 6.1 | 1.78472 / 25.72 | element 15 |
| 27 | -615.667 | 0.8 | air |  |
| 28 | infinity | 25 | 1.58913 / 61.25 |  |
| 29 | infinity | 3 | 1.5168 / 64.2 | cemented |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.94 | mm | 0.05 | printed | Comparative example 1, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop stands between the two cemented lenses; its place in the space is not printed.
- The F-number at the tele end is not printed; the table repeats the one at the wide end. The focal
  length and the half field there are calculated.
- The rear face of the cover glass and the distance to the display are not printed. Surface 30 is
  that face, and the last distance is the calculated focus.
- Printed back focus in air behind the last lens, from conditions (1) and (2): 30.40 and 30.35 mm.
  The table gives 30.81 mm for a screen at 2760 mm.
- The picture moves by 0.51 mm between the ends of the zoom, more than in the other examples. The
  focal length at the tele end fits (the zoom ratio is given as 1.3). No misprint could be proven,
  so the printed spaces are kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
