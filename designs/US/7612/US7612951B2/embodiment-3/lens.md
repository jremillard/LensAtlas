# Zoom projection lens, 17 elements, 64.97 to 129.9 mm

- lens: US7612951B2/embodiment-3
- source: US7612951B2
- example: Embodiment 3 (Tables 7 and 8) in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 64.975 to 129.92
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Konica Minolta for a projector. The rows run from the screen side to the
display. It has 17 elements with spherical surfaces only. The focal length is 64.97 to 129.9 mm. The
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

| position | focal length | d6 | d12 | d16 | d17 | d33 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 64.975 | 22.616 | 53.826 | 8.238 | 15.111 | 2 | 0.5715615 |
| 2 | 97.452 | 53.922 | 22.285 | 5.395 | 7.341 | 12.851 | 0.5280096 |
| 3 | 129.92 | 76.168 | 2 | 3.939 | 2.087 | 17.602 | 0.5456287 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.283 | 5 | 1.64769 / 33.84 | element 1 |
| 2 | 108.596 | 2.324 | air |  |
| 3 | 111.49 | 11.725 | 1.60311 / 60.69 | element 2 |
| 4 | 6391.41 | 0.2 | air |  |
| 5 | 328.894 | 5.169 | 1.497 / 81.61 | element 3 |
| 6 | -1497.14 | d6 | air |  |
| 7 | -614.307 | 3.5 | 1.48749 / 70.44 | element 4 |
| 8 | 63.742 | 10.105 | air |  |
| 9 | -112.618 | 2.5 | 1.48749 / 70.44 | element 5 |
| 10 | 109.01 | 2 | air |  |
| 11 | 94.557 | 3.51 | 1.7552 / 27.53 | element 6 |
| 12 | 295.388 | d12 | air |  |
| 13 | 103.051 | 5.731 | 1.834 / 37.34 | element 7 |
| 14 | -166.352 | 3.236 | air |  |
| 15 | -98.95 | 2 | 1.64769 / 33.84 | element 8 |
| 16 | 138.517 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -2693.603 | 2.5 | 1.5168 / 64.2 | element 9 |
| 19 | 69.013 | 2 | air |  |
| 20 | 58.185 | 10.291 | 1.497 / 81.61 | element 10 |
| 21 | -124.136 | 2.437 | air |  |
| 22 | 96.604 | 5.77 | 1.497 / 81.61 | element 11 |
| 23 | -539.849 | 3.371 | air |  |
| 24 | 32.815 | 10.449 | 1.497 / 81.61 | element 12 |
| 25 | 1408.193 | 3.169 | air |  |
| 26 | -253.779 | 3 | 1.58144 / 40.89 | element 13 |
| 27 | 25.538 | 21.57 | air |  |
| 28 | -27.133 | 2.5 | 1.5168 / 64.2 | element 14 |
| 29 | 153.927 | 2 | air |  |
| 30 | 150.267 | 11.413 | 1.497 / 81.61 | element 15 |
| 31 | -39.989 | 0.2 | air |  |
| 32 | -4350.096 | 6.384 | 1.497 / 81.61 | element 16 |
| 33 | -63.182 | d33 | air |  |
| 34 | 77.494 | 5.45 | 1.497 / 81.61 | element 17 |
| 35 | -55679.289 | 19 | air |  |
| 36 | infinity | 36 | 1.56883 / 56.04 | glass block or cover glass |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 | glass block or cover glass |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_34_35 | focal length of surfaces 34 to 35 alone | position 1 | 155.7 | mm | 0.623 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length of the whole lens, no F-number and no field. The focal lengths
  of the three positions are calculated.
- The image lies 0.5 mm behind the cover glass at all three positions when the screen is far away.
  This is also what the printed air equivalent back focal length says.
- The table was read by an AI from the text of the patent and traced before it was taken.
