# Projection zoom lens, 24 to 31 mm, f/1.7

- lens: US7173766B2/example-2
- source: US7173766B2
- example: Example 2, table 3 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens for a projector with reflecting chips and a prism behind the lens. The last lens is bent
so that light reflected at it does not come back to the chip as a ghost. By Matsushita Electric
Industrial Co., Ltd., from the patent "Zoom lens, image magnification projection system and video
projector using the zoom lens and rear projector and multi-vision system using the video projector".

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
| 1 | 23.9 | 1.7 | 27.81 | 3.0825 | 11.6199 | 2.213 | 1.27 | 12.96 |
| 2 | 31.06 | 1.7 | 22.11 | 2.939 | 0.4289 | 6.4804 | 9.299 | 12.103 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.648 | 6.5 | 1.8042 / 46.5 | element 1 |
| 2 | 188.068 | 0.2 | air |  |
| 3 | 41.959 | 1.6 | 1.7725 / 49.62 | element 2 |
| 4 | 23.133 | 7.7 | air |  |
| 5 | 316.256 | 1.5 | 1.60311 / 60.69 | element 3 |
| 6 | 25.598 | 10 | air |  |
| 7 | -42.359 | 1.4 | 1.497 / 81.61 | element 4 |
| 8 | 91.398 | d8 | air |  |
| 9 | 224.823 | 5 | 1.835 / 42.98 | element 5 |
| 10 | -80.326 | d10 | air |  |
| 11 | 43.25 | 8.4 | 1.64769 / 33.84 | element 6 |
| 12 | -32.362 | 1 | 1.80518 / 25.46 | cemented, element 7 |
| 13 | -81.239 | 18.4 | air |  |
| 14 | 49.32 | 5 | 1.4565 / 90.27 | element 8 |
| 15 | -24.951 | 1 | 1.58913 / 61.25 | cemented, element 9 |
| 16 | -39.851 | d16 | air |  |
| 17 | -116.231 | 2 | 1.71736 / 29.5 | element 10 |
| 18 | 43.783 | 5.1 | air |  |
| 19 | -18.518 | 1 | 1.7552 / 27.53 | element 11 |
| 20 | 54.935 | 8.1 | 1.62 / 62.19 | cemented, element 12 |
| 21 | -25.371 | 0.2 | air |  |
| 22 | -175.768 | 5.4 | 1.7725 / 49.62 | element 13 |
| 23 | -51.972 | 0.2 | air |  |
| 24 | 74.777 | 4.4 | 1.60311 / 60.69 | element 14 |
| 25 | infinity | d25 | air |  |
| 26 | 45.039 | 5.5 | 1.78472 / 25.72 | element 15 |
| 27 | 272.468 | 0.8 | air |  |
| 28 | infinity | 25 | 1.58913 / 61.25 |  |
| 29 | infinity | 3 | 1.5168 / 64.2 | cemented |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.9 | mm | 0.05 | printed | Example 2, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop stands between the two cemented lenses; its place in the space is not printed.
- The F-number at the tele end is not printed; the table repeats the one at the wide end. The focal
  length and the half field there are calculated.
- The rear face of the cover glass and the distance to the display are not printed. Surface 30 is
  that face, and the last distance is the calculated focus.
- Printed back focus in air behind the last lens, from conditions (1) and (2): 31.64 and 31.63 mm.
  The table gives 31.67 mm for a screen at 2760 mm.
- The picture moves by 0.86 mm between the ends of the zoom, more than in the other examples. The
  focal length at the tele end fits (the zoom ratio is given as 1.3). No misprint could be proven,
  so the printed spaces are kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
