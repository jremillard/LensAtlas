# Projection zoom lens, f/1.55 to 1.82

- lens: US7227693B2/embodiment-1
- source: US7227693B2
- example: Embodiment 1, tables 1 to 3 in text.md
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
| 1 | 1 | 1.55 | 31 | 0.288 | 0.472 | 0.044 | 0.028 |
| 2 | 1.2 | 1.82 | 26.2 | 0.134 | 0.3 | 0.324 | 0.074 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.146 | 0.169 | 1.7725 / 49.6 | element 1 |
| 2 | 9.427 | 0.006 | air |  |
| 3 | 2.06 | 0.079 | 1.70154 / 41.2 | element 2 |
| 4 | 0.858 | 0.201 | air |  |
| 5 | 1.857 | 0.06 | 1.62041 / 60.3 | element 3 |
| 6 | 0.995 | 0.279 | air |  |
| 7 | -2.803 | 0.062 | 1.51633 / 64.1 | element 4 |
| 8 | 4.223 | d8 | air |  |
| 9 | 1.993 | 0.212 | 1.83481 / 42.7 | element 5 |
| 10 | -3.674 | 0.012 | air |  |
| 11 | 1.234 | 0.149 | 1.834 / 37.2 | element 6 |
| 12 | 3.775 | 0.053 | 1.48749 / 70.2 | cemented, element 7 |
| 13 | 0.952 | d13 | air |  |
| 14 | -2.008 | 0.05 | 1.51742 / 52.4 | element 8 |
| 15 | -6.818 | 0.006 | air |  |
| 16 | 2.042 | 0.226 | 1.58913 / 61.2 | element 9 |
| 17 | -0.881 | 0.052 | 1.80518 / 25.4 | cemented, element 10 |
| 18 | -1.42 | d18 | air |  |
| 19 | 1.75 | 0.05 | 1.62004 / 36.3 | element 11 |
| 20 | 1.035 | 0.243 | air |  |
| 21 | -0.727 | 0.044 | 1.84666 / 23.8 | element 12 |
| 22 | 2.142 | 0.354 | 1.58913 / 61.2 | cemented, element 13 |
| 23 | -0.973 | 0.007 | air |  |
| 24 | 7.154 | 0.242 | 1.834 / 37.2 | element 14 |
| 25 | -2.297 | d25 | air |  |
| 26 | 2.318 | 0.238 | 1.834 / 37.2 | element 15 |
| 27 | -17.866 | 0.321 | air |  |
| 28 | infinity | 1.252 | 1.5168 / 64.2 |  |
| 29 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.003 | printed | Embodiment 1, tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.003 | printed | Embodiment 1, tables 1 to 3 in text.md |
| image | distance of the focus from the last surface | position 1 | 0 | mm | 0.006 | printed | Embodiment 1, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last two surfaces are the prism in front of the display; the display stands directly behind
  it.
- Focal lengths of the groups follow as printed: f2/f3 = 0.549 and f5/fw = 2.473. The fourth group
  has nearly no power (printed |f4/fw| = 885.877).
- The table was read by an AI from the text of the patent and traced before it was taken.
