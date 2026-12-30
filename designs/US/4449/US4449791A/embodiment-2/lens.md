# Copying zoom lens, 13 elements, 32.039 to 91.988 mm

- lens: US4449791A/embodiment-2
- source: US4449791A
- example: Second Embodiment in text.md
- type: copying zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 32.039 to 91.988
- magnification: -0.086 to -0.308
- wavelength_um: 0.5876
- reading: AI

## Description

A copying zoom lens by Nippon Kogaku K.K. from the patent "Three-group zoom lens". It has 13
elements with spherical surfaces only. The focal length is 32.039 to 91.988 mm. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 13. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | d5 | d13 | d24 |
|---|---|---|---|---|---|---|
| 1 | 32.039 | -0.086 | 349.47127 | 1.716 | 36.947 | 43.01462 |
| 2 | 44.099 | -0.118 | 345.35308 | 12.516 | 26.147 | 48.52245 |
| 3 | 64.788 | -0.183 | 333.20349 | 24.516 | 14.147 | 58.42838 |
| 4 | 91.988 | -0.308 | 316.31377 | 35.516 | 3.147 | 75.75077 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.265 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 56.371 | 7 | 1.67025 / 57.6 | element 2 |
| 3 | 294.111 | 0.1 | air |  |
| 4 | 50.95 | 4.3 | 1.713 / 54 | element 3 |
| 5 | 86.42 | d5 | air |  |
| 6 | 51.013 | 1 | 1.744 / 45.1 | element 4 |
| 7 | 16.136 | 4.6 | air |  |
| 8 | -64.087 | 2.75 | 1.71736 / 29.5 | element 5 |
| 9 | -32.942 | 1.4 | air |  |
| 10 | -31.525 | 1 | 1.6223 / 53.1 | element 6 |
| 11 | 56.459 | 1.2 | air |  |
| 12 | 28.476 | 3.2 | 1.71736 / 29.5 | element 7 |
| 13 | 109.727 | d13 | air |  |
| 14 | 34.938 | 2.6 | 1.62041 / 60.3 | element 8 |
| 15 | -38.235 | 0.9 | 1.80518 / 25.4 | element 9 |
| 16 | -97.81 | 0.1 | air |  |
| 17 | 17.003 | 3 | 1.56384 / 60.8 | element 10 |
| 18 | 37.067 | 4 | air |  |
| 19 | 294.676 | 3.8 | 1.78797 / 47.5 | element 11 |
| 20 | 15.549 | 3.3 | air |  |
| 21 | 348.425 | 1.8 | 1.49782 / 82.3 | element 12 |
| 22 | -34.381 | 0.1 | air |  |
| 23 | 23.524 | 2.7 | 1.49782 / 82.3 | element 13 |
| 24 | 62.146 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 105 | mm | 0.15 | printed | Second Embodiment in text.md |
| fg2 | focal length of group 2, surfaces 6 to 13 |  | -31.932 | mm | 0.15 | printed | Second Embodiment in text.md |
| fg3 | focal length of group 3, surfaces 14 to 24 |  | 36.385 | mm | 0.15 | printed | Second Embodiment in text.md |
| image_1 | image distance from the last surface | position 1 | 43.015 | mm | 0.15 | printed | Second Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 48.542 | mm | 0.15 | printed | Second Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 58.399 | mm | 0.15 | printed | Second Embodiment in text.md |
| image_4 | image distance from the last surface | position 4 | 75.707 | mm | 0.15 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The claim prints the radius of surface 21 as 348.245. The table is kept; the focal lengths do not
  decide it.
- The lens copies at a changing magnification. The patent prints the magnification and the image
  distance; the object distance is calculated from the magnification.
- The printed aperture ratio 1:5.9 to 1:20.1 is the effective one on the image side.
- The table was read by an AI from the text of the patent and traced before it was taken.
