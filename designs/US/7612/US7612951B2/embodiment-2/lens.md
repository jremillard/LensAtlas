# Zoom projection lens, 16 elements, 35.38 to 45.91 mm

- lens: US7612951B2/embodiment-2
- source: US7612951B2
- example: Embodiment 2 (Tables 5 and 6) in text.md
- type: zoom projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.384 to 45.912
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Konica Minolta for a projector. The rows run from the screen side to the
display. It has 16 elements with spherical surfaces only. The focal length is 35.38 to 45.91 mm. The
last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d10 | d12 | d16 | d19 | d29 | d37 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.384 | 17.174 | 40.81 | 3.985 | 30.07 | 7.581 | 4.196 | 0.5295643 |
| 2 | 40.654 | 17.174 | 25.716 | 19.079 | 20.351 | 11.188 | 10.308 | 0.5300013 |
| 3 | 45.912 | 17.174 | 13.175 | 31.62 | 10.286 | 16.21 | 15.351 | 0.5304653 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.18 | 11.431 | 1.58913 / 61.25 | element 1 |
| 2 | 11824.525 | 1.851 | air |  |
| 3 | 108.956 | 4.196 | 1.48749 / 70.44 | element 2 |
| 4 | 42.769 | 12.004 | air |  |
| 5 | -2307.391 | 2.9 | 1.58913 / 61.25 | element 3 |
| 6 | 63.884 | 11.679 | air |  |
| 7 | -57.327 | 2.6 | 1.72342 / 37.99 | element 4 |
| 8 | 281.604 | d8 | air |  |
| 9 | -216.928 | 10 | 1.713 / 53.94 | element 5 |
| 10 | -60.538 | d10 | air |  |
| 11 | 81.424 | 6.3 | 1.7433 / 49.22 | element 6 |
| 12 | 1059.311 | d12 | air |  |
| 13 | -139.477 | 2.2 | 1.5168 / 64.2 | element 7 |
| 14 | 66.098 | 0.01 | 1.55 / 47 | cement |
| 15 | 66.098 | 4.963 | 1.834 / 37.34 | element 8 |
| 16 | 597.85 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 66.298 | 3.425 | 1.497 / 81.61 | element 9 |
| 19 | 209.024 | d19 | air |  |
| 20 | 46.3 | 6.522 | 1.497 / 81.61 | element 10 |
| 21 | -74.547 | 0.233 | air |  |
| 22 | -123.878 | 1.7 | 1.64769 / 33.84 | element 11 |
| 23 | 36.075 | 8.986 | air |  |
| 24 | -28.373 | 1.9 | 1.8061 / 33.27 | element 12 |
| 25 | 63.891 | 0.01 | 1.55 / 47 | cement |
| 26 | 63.891 | 9.525 | 1.618 / 63.39 | element 13 |
| 27 | -39.913 | 0.1 | air |  |
| 28 | 136.466 | 8.543 | 1.497 / 81.61 | element 14 |
| 29 | -69.653 | d29 | air |  |
| 30 | 248.66 | 4.18 | 1.497 / 81.61 | element 15 |
| 31 | -280.599 | 0.1 | air |  |
| 32 | 100.092 | 5.761 | 1.78472 / 25.72 | element 16 |
| 33 | -536.25 | 20 | air |  |
| 34 | infinity | 36 | 1.56883 / 56.04 | glass block or cover glass |
| 35 | infinity | 4 | air |  |
| 36 | infinity | 3 | 1.48749 / 70.44 | glass block or cover glass |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_30_33 | focal length of surfaces 30 to 33 alone | position 1 | 77.2 | mm | 0.309 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length of the whole lens, no F-number and no field. The focal lengths
  of the three positions are calculated.
- The image lies 0.5 mm behind the cover glass at all three positions when the screen is far away.
  This is also what the printed air equivalent back focal length says.
- The two thin layers of 0.01 mm with index 1.55 are the cement of the doublets.
- Surface 33: the patent prints 100.092, the same number as for surface 32. Used is -536.25. It
  follows from the printed focal length of 77.2 for lenses G15 and G16 together; then the image lies
  at the right place at all three positions, to 0.03 mm, and the rays are sharp. The value was
  calculated, its last digits are uncertain.
- The table was read by an AI from the text of the patent and traced before it was taken.
