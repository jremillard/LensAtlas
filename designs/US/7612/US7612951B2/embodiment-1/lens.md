# Zoom projection lens, 16 elements, 52.65 to 85.36 mm

- lens: US7612951B2/embodiment-1
- source: US7612951B2
- example: Embodiment 1 (Tables 1 and 2) in text.md
- type: zoom projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.646 to 85.357
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Konica Minolta for a projector. The rows run from the screen side to the
display. It has 16 elements with spherical surfaces only. The focal length is 52.65 to 85.36 mm. The
last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d12 | d18 | d37 |
|---|---|---|---|---|---|
| 1 | 52.646 | 9.931 | 38.537 | 5.869 | 0.5257043 |
| 2 | 65.121 | 25.285 | 19.534 | 9.519 | 0.5450335 |
| 3 | 85.357 | 43.295 | 5.943 | 5.099 | 0.5228976 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.516 | 5 | 1.672 / 32.17 | element 1 |
| 2 | 89.927 | 1.988 | air |  |
| 3 | 88.934 | 19.417 | 1.5168 / 64.2 | element 2 |
| 4 | -748.055 | 0.6 | air |  |
| 5 | 128.484 | 9.934 | 1.5168 / 64.2 | element 3 |
| 6 | 583.546 | d6 | air |  |
| 7 | 109.884 | 4 | 1.497 / 81.61 | element 4 |
| 8 | 39.745 | 12.459 | air |  |
| 9 | -120.635 | 2.5 | 1.497 / 81.61 | element 5 |
| 10 | 50.99 | 7.436 | air |  |
| 11 | 54.127 | 5.652 | 1.6727 / 32.17 | element 6 |
| 12 | 118.936 | d12 | air |  |
| 13 | -42.049 | 3 | 1.497 / 81.61 | element 7 |
| 14 | -90.6 | 5.77 | air |  |
| 15 | -57.949 | 3 | 1.67003 / 47.2 | element 8 |
| 16 | 1373.702 | 6.891 | air |  |
| 17 | -686.398 | 8.125 | 1.6968 / 55.46 | element 9 |
| 18 | -54.236 | d18 | air |  |
| 19 | infinity | 20 | air | stop |
| 20 | 105.309 | 5.213 | 1.67003 / 47.2 | element 10 |
| 21 | 1469.27 | 5 | air |  |
| 22 | 95.02 | 2 | 1.713 / 53.94 | element 11 |
| 23 | 47.282 | 3.259 | air |  |
| 24 | 62.656 | 7.618 | 1.497 / 81.61 | element 12 |
| 25 | -762.282 | 40.648 | air |  |
| 26 | 101.752 | 10.671 | 1.497 / 81.61 | element 13 |
| 27 | -68.34 | 2.579 | air |  |
| 28 | -128.128 | 5 | 1.8061 / 40.72 | element 14 |
| 29 | 58.492 | 10 | air |  |
| 30 | 82.682 | 11.708 | 1.497 / 81.61 | element 15 |
| 31 | -151.641 | 3.725 | air |  |
| 32 | 96.325 | 9.702 | 1.497 / 81.61 | element 16 |
| 33 | -525.945 | 15.3 | air |  |
| 34 | infinity | 85 | 1.5168 / 64.2 | glass block or cover glass |
| 35 | infinity | 5 | air |  |
| 36 | infinity | 3 | 1.50847 / 61.19 | glass block or cover glass |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_32_33 | focal length of surfaces 32 to 33 alone | position 1 | 164.7 | mm | 0.659 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length of the whole lens, no F-number and no field. The focal lengths
  of the three positions are calculated.
- The image lies 0.5 mm behind the cover glass at all three positions when the screen is far away.
  This is also what the printed air equivalent back focal length says.
- The table was read by an AI from the text of the patent and traced before it was taken.
