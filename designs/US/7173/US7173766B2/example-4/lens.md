# Projection zoom lens, 24 to 31 mm, f/1.7

- lens: US7173766B2/example-4
- source: US7173766B2
- example: Example 4, table 8 in text.md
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
| 1 | 24.04 | 1.7 | 27.66 | 4.516 | 10.0224 | 2.213 | 1.27 | 13.002 |
| 2 | 30.98 | 1.7 | 22.15 | 2.939 | 0.4289 | 7.2455 | 7.4146 | 12.805 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.89 | 6.5 | 1.8042 / 46.5 | element 1 |
| 2 | 172.046 | 0.2 | air |  |
| 3 | 37.911 | 1.6 | 1.7725 / 49.62 | element 2 |
| 4 | 22.443 | 7.7 | air |  |
| 5 | 191.381 | 1.5 | 1.60311 / 60.69 | element 3 |
| 6 | 25.247 | 10 | air |  |
| 7 | -39.874 | 1.4 | 1.497 / 81.61 | element 4 |
| 8 | 79.792 | d8 | air |  |
| 9 | 188.618 | 5 | 1.835 / 42.98 | element 5 |
| 10 | -80.838 | d10 | air |  |
| 11 | 51.905 | 8.4 | 1.64769 / 33.84 | element 6 |
| 12 | -28.826 | 1 | 1.80518 / 25.46 | cemented, element 7 |
| 13 | -70.278 | 18.4 | air |  |
| 14 | 60.515 | 5 | 1.4565 / 90.27 | element 8 |
| 15 | -33.341 | 1 | 1.58913 / 61.25 | cemented, element 9 |
| 16 | -40.018 | d16 | air |  |
| 17 | -2321.494 | 2 | 1.71736 / 29.5 | element 10 |
| 18 | 39.883 | 5.5 | air |  |
| 19 | -18.28 | 1 | 1.7552 / 27.53 | element 11 |
| 20 | 61.351 | 8.1 | 1.60311 / 60.69 | cemented, element 12 |
| 21 | -27.55 | 0.2 | air |  |
| 22 | -72.107 | 5.4 | 1.7725 / 49.62 | element 13 |
| 23 | -37.134 | 0.2 | air |  |
| 24 | 57.457 | 4.4 | 1.60311 / 60.69 | element 14 |
| 25 | infinity | d25 | air |  |
| 26 | 46.607 | 5.5 | 1.78472 / 25.72 | element 15 |
| 27 | 167.958 | 0.8 | air |  |
| 28 | infinity | 25 | 1.58913 / 61.25 |  |
| 29 | infinity | 3 | 1.5168 / 64.2 | cemented |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.04 | mm | 0.05 | printed | Example 4, table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop stands between the two cemented lenses; its place in the space is not printed.
- The F-number at the tele end is not printed; the table repeats the one at the wide end. The focal
  length and the half field there are calculated.
- The rear face of the cover glass and the distance to the display are not printed. Surface 30 is
  that face, and the last distance is the calculated focus.
- Printed back focus in air behind the last lens, from conditions (1) and (2): 31.67 and 31.69 mm.
  The table gives 31.72 mm for a screen at 2760 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
