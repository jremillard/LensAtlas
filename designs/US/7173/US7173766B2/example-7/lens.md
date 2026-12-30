# Projection zoom lens, 24 to 31 mm, f/1.7

- lens: US7173766B2/example-7
- source: US7173766B2
- example: Example 7, table 12 in text.md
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
| 1 | 24.06 | 1.7 | 27.64 | 3.4616 | 10.5437 | 2.2131 | 1.27 | 12.965 |
| 2 | 31.01 | 1.7 | 22.14 | 2.939 | 0.4289 | 6.917 | 7.2171 | 12.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.424 | 6.5 | 1.8042 / 46.5 | element 1 |
| 2 | 187.65 | 0.2 | air |  |
| 3 | 36.414 | 1.6 | 1.7725 / 49.62 | element 2 |
| 4 | 22.255 | 7.7 | air |  |
| 5 | 264.148 | 1.5 | 1.60311 / 60.69 | element 3 |
| 6 | 23.834 | 10 | air |  |
| 7 | -37.729 | 1.4 | 1.497 / 81.61 | element 4 |
| 8 | 111.551 | d8 | air |  |
| 9 | -1402.124 | 5 | 1.835 / 42.98 | element 5 |
| 10 | -65.737 | d10 | air |  |
| 11 | 43.154 | 8.4 | 1.64769 / 33.84 | element 6 |
| 12 | -29.676 | 1 | 1.80518 / 25.46 | cemented, element 7 |
| 13 | -73.408 | 18.4 | air |  |
| 14 | 49.403 | 5 | 1.4565 / 90.27 | element 8 |
| 15 | -25.516 | 1 | 1.58913 / 61.25 | cemented, element 9 |
| 16 | -39.01 | d16 | air |  |
| 17 | -169.873 | 2 | 1.71736 / 29.5 | element 10 |
| 18 | 43.217 | 5.6 | air |  |
| 19 | -18.026 | 1 | 1.7552 / 27.53 | element 11 |
| 20 | 62.357 | 8.1 | 1.60311 / 60.69 | cemented, element 12 |
| 21 | -24.963 | 0.2 | air |  |
| 22 | -149.985 | 5.4 | 1.7725 / 49.62 | element 13 |
| 23 | -49.888 | 0.2 | air |  |
| 24 | 68.536 | 4.4 | 1.60311 / 60.69 | element 14 |
| 25 | infinity | d25 | air |  |
| 26 | 44.922 | 5.5 | 1.75211 / 25.05 | element 15 |
| 27 | 222.055 | 0.8 | air |  |
| 28 | infinity | 25 | 1.58913 / 61.25 |  |
| 29 | infinity | 3 | 1.5168 / 64.2 | cemented |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.06 | mm | 0.05 | printed | Example 7, table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop stands between the two cemented lenses; its place in the space is not printed.
- The F-number at the tele end is not printed; the table repeats the one at the wide end. The focal
  length and the half field there are calculated.
- The rear face of the cover glass and the distance to the display are not printed. Surface 30 is
  that face, and the last distance is the calculated focus.
- Printed back focus in air behind the last lens, from conditions (1) and (2): 31.64 and 31.67 mm.
  The table gives 31.68 mm for a screen at 2760 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
