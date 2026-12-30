# Projection zoom lens, 24 to 31 mm, f/1.8, comparative example

- lens: US7173766B2/comparative-example-2
- source: US7173766B2
- example: Comparative example 2, table 6 in text.md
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
- Stop: 8.75 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: calculated, the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d17 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 23.94 | 1.8 | 27.75 | 6.2601 | 10.3603 | 2.213 | 1.31 | 12.224 |
| 2 | 30.92 | 1.8 | 22.18 | 2.859 | 0.4289 | 10.2669 | 6.5895 | 12.103 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.057 | 6.5 | 1.8042 / 46.5 | element 1 |
| 2 | 262.785 | 0.2 | air |  |
| 3 | 42.319 | 1.6 | 1.7725 / 49.62 | element 2 |
| 4 | 23.943 | 9.3 | air |  |
| 5 | -280.845 | 1.5 | 1.60311 / 60.69 | element 3 |
| 6 | 28.623 | 7.7 | air |  |
| 7 | -59.999 | 1.4 | 1.497 / 81.61 | element 4 |
| 8 | 124.924 | d8 | air |  |
| 9 | 171.496 | 5 | 1.835 / 42.98 | element 5 |
| 10 | -57.464 | d10 | air |  |
| 11 | 32.268 | 8.4 | 1.64769 / 33.84 | element 6 |
| 12 | 41.969 | 17.5 | air |  |
| 13 | 34.859 | 4.8 | 1.4565 / 90.27 | element 7 |
| 14 | -52.047 | 0.7 | air |  |
| 15 | -145.062 | 3.7 | 1.497 / 81.61 | element 8 |
| 16 | -25.826 | 1 | 1.58913 / 61.25 | cemented, element 9 |
| 17 | -121.754 | d17 | air |  |
| 18 | 46.146 | 2.2 | 1.71736 / 29.5 | element 10 |
| 19 | 25.405 | 5.6 | air |  |
| 20 | -18.502 | 1 | 1.7552 / 27.53 | element 11 |
| 21 | 41.453 | 9.1 | 1.60311 / 60.69 | cemented, element 12 |
| 22 | -31.914 | 0.2 | air |  |
| 23 | -263.903 | 5.5 | 1.7725 / 49.62 | element 13 |
| 24 | -43.67 | 0.2 | air |  |
| 25 | 51.494 | 5.7 | 1.60311 / 60.69 | element 14 |
| 26 | 211.276 | d26 | air |  |
| 27 | 83.49 | 6.1 | 1.78472 / 25.72 | element 15 |
| 28 | -214.371 | 0.8 | air |  |
| 29 | infinity | 25 | 1.58913 / 61.25 |  |
| 30 | infinity | 3 | 1.5168 / 64.2 | cemented |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.94 | mm | 0.05 | printed | Comparative example 2, table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not printed for this example. In the others it stands in the long space
  in the middle.
- The F-number at the tele end is not printed; the table repeats the one at the wide end. The focal
  length and the half field there are calculated.
- The zoom table names the moving spaces d8, d10, d16 and d25, as in the other examples. This lens
  has one surface more, and d16 and d25 are the thicknesses of lenses. With the values at spaces 17
  and 26 the focal length is 23.96 (printed 23.94) and 30.92 mm, and the picture stays in place
  within 0.02 mm. With the printed names it is 23.76 and 28.20 mm, and the picture moves by 2.5 mm.
  The table here has 17 and 26.
- The rear face of the cover glass and the distance to the display are not printed. Surface 31 is
  that face, and the last distance is the calculated focus.
- Printed back focus in air behind the last lens, from conditions (1) and (2): 30.88 and 30.77 mm.
  The table gives 30.94 mm for a screen at 2760 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
