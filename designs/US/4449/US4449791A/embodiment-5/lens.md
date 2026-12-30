# Copying zoom lens, 15 elements, 45.496 to 91.093 mm

- lens: US4449791A/embodiment-5
- source: US4449791A
- example: Fifth Embodiment in text.md
- type: copying zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 45.496 to 91.093
- magnification: -0.127 to -0.308
- wavelength_um: 0.5876
- reading: AI

## Description

A copying zoom lens by Nippon Kogaku K.K. from the patent "Three-group zoom lens". It has 15
elements with spherical surfaces only. The focal length is 45.496 to 91.093 mm. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 15. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | d5 | d15 | d27 |
|---|---|---|---|---|---|---|
| 1 | 45.496 | -0.127 | 345.58539 | 1.117 | 28.201 | 57.7992 |
| 2 | 60.387 | -0.173 | 340.1929 | 10.236 | 19.082 | 63.81774 |
| 3 | 78.219 | -0.241 | 332.10638 | 18.855 | 10.464 | 71.3277 |
| 4 | 91.093 | -0.308 | 325.44727 | 24.667 | 4.652 | 77.71311 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.21 | 1.7 | 1.8052 / 25.4 | element 1 |
| 2 | 39.5 | 6 | 1.6703 / 57.6 | element 2 |
| 3 | 171.73 | 0.1 | air |  |
| 4 | 41.31 | 3.3 | 1.713 / 54 | element 3 |
| 5 | 62.29 | d5 | air |  |
| 6 | 31.09 | 0.9 | 1.5512 / 49.6 | element 4 |
| 7 | 15.22 | 3.2 | air |  |
| 8 | 77.26 | 0.9 | 1.5512 / 49.6 | element 5 |
| 9 | 27.29 | 2.9 | air |  |
| 10 | -57.16 | 2.1 | 1.7174 / 29.5 | element 6 |
| 11 | -27.49 | 1.5 | air |  |
| 12 | -23.66 | 0.9 | 1.6223 / 53.1 | element 7 |
| 13 | 371.78 | 0.1 | air |  |
| 14 | 30.22 | 2.1 | 1.7174 / 29.5 | element 8 |
| 15 | 80.73 | d15 | air |  |
| 16 | 38.44 | 2.5 | 1.6204 / 60.3 | element 9 |
| 17 | -35.07 | 1 | 1.8052 / 25.4 | element 10 |
| 18 | -64.96 | 0.1 | air |  |
| 19 | 18.76 | 1.9 | 1.6031 / 60.7 | element 11 |
| 20 | 35.56 | 4.6 | air |  |
| 21 | -3930.79 | 2.1 | 1.788 / 47.5 | element 12 |
| 22 | 19.04 | 2.4 | air |  |
| 23 | -72.39 | 1 | 1.6127 / 44.4 | element 13 |
| 24 | 39.08 | 3.8 | 1.5182 / 59 | element 14 |
| 25 | -26.93 | 0.1 | air |  |
| 26 | 32.53 | 2.3 | 1.5186 / 70.1 | element 15 |
| 27 | 298.36 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 87.184 | mm | 0.15 | printed | Fifth Embodiment in text.md |
| fg2 | focal length of group 2, surfaces 6 to 15 |  | -32.482 | mm | 0.15 | printed | Fifth Embodiment in text.md |
| fg3 | focal length of group 3, surfaces 16 to 27 |  | 40.069 | mm | 0.15 | printed | Fifth Embodiment in text.md |
| image_1 | image distance from the last surface | position 1 | 57.76 | mm | 0.15 | printed | Fifth Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 63.789 | mm | 0.15 | printed | Fifth Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 71.272 | mm | 0.15 | printed | Fifth Embodiment in text.md |
| image_4 | image distance from the last surface | position 4 | 77.622 | mm | 0.15 | printed | Fifth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens copies at a changing magnification. The patent prints the magnification and the image
  distance; the object distance is calculated from the magnification.
- The printed aperture ratio 1:6.3 to 1:15.4 is the effective one on the image side.
- The radius of surface 24 is printed as "r_24 - 39.08" in the table and as 39.08 in the claims.
- The table was read by an AI from the text of the patent and traced before it was taken.
