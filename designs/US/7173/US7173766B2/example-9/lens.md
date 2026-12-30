# Projection zoom lens, 24 to 31 mm, f/1.7

- lens: US7173766B2/example-9
- source: US7173766B2
- example: Example 9, table 14 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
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

- Object at a distance of 2760 from surface 1.
- Stop: 9.25 behind surface 14, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: calculated, the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d11 | d17 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 23.92 | 2760 | 1.7 | 27.77 | 11.1774 | 2.2131 | 1.27 | 13.218 |
| 2 | 30.9 | 2760 | 1.7 | 22.2 | 0.4289 | 7.153 | 7.0796 | 13.083 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.793 | 6.5 | 1.8042 / 46.5 | element 1 |
| 2 | 178.095 | 0.2 | air |  |
| 3 | 33.372 | 1.6 | 1.7725 / 49.62 | element 2 |
| 4 | 22.126 | 7.7 | air |  |
| 5 | 148.691 | 1.5 | 1.60311 / 60.69 | element 3 |
| 6 | 23.067 | 10 | air |  |
| 7 | -41.51 | 1.4 | 1.497 / 81.61 | element 4 |
| 8 | 109.8 | 0 | air |  |
| 9 | infinity | 4.8 | air |  |
| 10 | -125.595 | 5 | 1.83481 / 42.72 | element 5 |
| 11 | -55.879 | d11 | air |  |
| 12 | 40.772 | 8.4 | 1.64769 / 33.84 | element 6 |
| 13 | -31.187 | 1 | 1.80518 / 25.46 | cemented, element 7 |
| 14 | -82.137 | 18.5 | air |  |
| 15 | 47.721 | 5.9 | 1.4565 / 90.27 | element 8 |
| 16 | -26.281 | 1 | 1.58913 / 61.25 | cemented, element 9 |
| 17 | -42.046 | d17 | air |  |
| 18 | -473.4 | 2 | 1.71736 / 29.5 | element 10 |
| 19 | 39.296 | 5.1 | air |  |
| 20 | -18.15 | 1 | 1.7552 / 27.53 | element 11 |
| 21 | 53.074 | 8.7 | 1.60311 / 60.69 | cemented, element 12 |
| 22 | -25.409 | 0.2 | air |  |
| 23 | -358.4 | 3.7 | 1.7725 / 49.62 | element 13 |
| 24 | -63.345 | 0.2 | air |  |
| 25 | 75.997 | 4.4 | 1.60311 / 60.69 | element 14 |
| 26 | -3162.74 | d26 | air |  |
| 27 | 47.587 | 5.5 | 1.78472 / 25.72 | element 15 |
| 28 | 449.074 | 0.8 | air |  |
| 29 | infinity | 25 | 1.58913 / 61.25 |  |
| 30 | infinity | 3 | 1.5168 / 64.2 | cemented |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.92 | mm | 0.05 | printed | Example 9, table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop stands between the two cemented lenses; its place in the space is not printed.
- The F-number at the tele end is not printed; the table repeats the one at the wide end. The focal
  length and the half field there are calculated.
- The rear face of the cover glass and the distance to the display are not printed. Surface 31 is
  that face, and the last distance is the calculated focus.
- Printed back focus in air behind the last lens, from conditions (1) and (2): 31.69 and 31.75 mm.
  The table gives 31.73 mm for a screen at 2760 mm.
- Focusing: d8 = 0 for a screen at 2760 mm (the table), 0.19 at 1380 mm, -0.11 at 5470 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
