# Projection zoom lens, f/1.55 to 1.82

- lens: US7227693B2/embodiment-2
- source: US7227693B2
- example: Embodiment 2, tables 4 to 6 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Fast zoom lens for a projector with three liquid crystal displays, telecentric toward the display.
Three of its five groups move. By Fujinon Corporation, from the patent "Zoom lens and projection
display device using the zoom lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent gives all lengths for a focal length of 1. They count as mm here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.55 | 31 | 0.258 | 0.45 | 0.048 | 0.03 |
| 2 | 1.2 | 1.82 | 26.2 | 0.104 | 0.29 | 0.312 | 0.08 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.866 | 0.188 | 1.713 / 53.9 | element 1 |
| 2 | 9.844 | 0.006 | air |  |
| 3 | 2.002 | 0.075 | 1.8061 / 40.9 | element 2 |
| 4 | 0.842 | 0.186 | air |  |
| 5 | 1.64 | 0.065 | 1.56384 / 60.7 | element 3 |
| 6 | 0.973 | 0.293 | air |  |
| 7 | -2.387 | 0.061 | 1.48749 / 70.2 | element 4 |
| 8 | 6.212 | d8 | air |  |
| 9 | 1.784 | 0.22 | 1.83481 / 42.7 | element 5 |
| 10 | -4.216 | 0.006 | air |  |
| 11 | 1.231 | 0.149 | 1.834 / 37.2 | element 6 |
| 12 | 3.146 | 0.054 | 1.48749 / 70.2 | cemented, element 7 |
| 13 | 0.877 | d13 | air |  |
| 14 | -1.988 | 0.05 | 1.51742 / 52.4 | element 8 |
| 15 | -6.698 | 0.007 | air |  |
| 16 | 1.966 | 0.228 | 1.62041 / 61.2 | element 9 |
| 17 | -0.91 | 0.054 | 1.80518 / 25.4 | cemented, element 10 |
| 18 | -1.51 | d18 | air |  |
| 19 | 1.528 | 0.052 | 1.62004 / 36.3 | element 11 |
| 20 | 0.957 | 0.262 | air |  |
| 21 | -0.669 | 0.052 | 1.84666 / 23.8 | element 12 |
| 22 | 3.213 | 0.346 | 1.58913 / 61.2 | cemented, element 13 |
| 23 | -0.926 | 0.006 | air |  |
| 24 | 11.582 | 0.245 | 1.83481 / 42.7 | element 14 |
| 25 | -1.997 | d25 | air |  |
| 26 | 2.294 | 0.231 | 1.834 / 37.2 | element 15 |
| 27 | -24.099 | 0.325 | air |  |
| 28 | infinity | 1.252 | 1.5168 / 64.2 |  |
| 29 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.003 | printed | Embodiment 2, tables 4 to 6 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.003 | printed | Embodiment 2, tables 4 to 6 in text.md |
| image | distance of the focus from the last surface | position 1 | 0 | mm | 0.006 | printed | Embodiment 2, tables 4 to 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two surfaces are the prism in front of the display; the display stands directly behind
  it.
- Focal lengths of the groups follow as printed: f2/f3 = 0.611 and f5/fw = 2.521. The fourth group
  has nearly no power (printed |f4/fw| = 41.588).
- The table was read by an AI from the text of the patent and traced before it was taken.
