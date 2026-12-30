# Copying zoom lens, 14 elements, 31.832 to 79.492 mm

- lens: US4449791A/embodiment-4
- source: US4449791A
- example: Fourth Embodiment in text.md
- type: copying zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 31.832 to 79.492
- magnification: -0.04 to -0.105
- wavelength_um: 0.5876
- reading: AI

## Description

A copying zoom lens by Nippon Kogaku K.K. from the patent "Three-group zoom lens". It has 14
elements with spherical surfaces only. The focal length is 31.832 to 79.492 mm. The table gives 4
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

| position | focal length | magnification | object distance | d5 | d15 | d26 |
|---|---|---|---|---|---|---|
| 1 | 31.832 | -0.04 | 746.9229 | 2.515 | 43.313 | 53.89402 |
| 2 | 48.263 | -0.06 | 747.4407 | 14.072 | 25.056 | 60.56127 |
| 3 | 63.416 | -0.08 | 748.01541 | 18.818 | 13.03 | 67.81367 |
| 4 | 79.492 | -0.105 | 748.9765 | 17.139 | 1.868 | 80.624 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.75 | 2.4 | 1.8052 / 25.4 | element 1 |
| 2 | 60.68 | 11 | 1.6703 / 57.6 | element 2 |
| 3 | 468.51 | 0.1 | air |  |
| 4 | 43.06 | 4.3 | 1.717 / 48.1 | element 3 |
| 5 | 57.29 | d5 | air |  |
| 6 | 42.81 | 1.2 | 1.4978 / 82.3 | element 4 |
| 7 | 19.56 | 10 | air |  |
| 8 | 576.6 | 1.2 | 1.4978 / 82.3 | element 5 |
| 9 | 24.6 | 7.5 | air |  |
| 10 | -76.36 | 3.5 | 1.7234 / 38 | element 6 |
| 11 | -39.2 | 1.8 | air |  |
| 12 | -40.87 | 1.2 | 1.6223 / 53.1 | element 7 |
| 13 | -123.32 | 0.1 | air |  |
| 14 | 20.55 | 2.6 | 1.7283 / 28.3 | element 8 |
| 15 | 22.48 | d15 | air |  |
| 16 | 31.18 | 2.1 | 1.6237 / 47.1 | element 9 |
| 17 | -98.5 | 1 | 1.795 / 28.6 | element 10 |
| 18 | 91.8 | 0.1 | air |  |
| 19 | 20.74 | 1.9 | 1.6204 / 60.3 | element 11 |
| 20 | 62.37 | 4.5 | air |  |
| 21 | -44.93 | 1.1 | 1.717 / 48.1 | element 12 |
| 22 | 24.86 | 1.8 | air |  |
| 23 | -1197.33 | 3 | 1.4978 / 82.3 | element 13 |
| 24 | -21.98 | 0.1 | air |  |
| 25 | 39.91 | 2.1 | 1.4978 / 82.3 | element 14 |
| 26 | -168.56 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 114.1 | mm | 0.35 | printed | Fourth Embodiment in text.md |
| fg2 | focal length of group 2, surfaces 6 to 15 |  | -32.3 | mm | 0.15 | printed | Fourth Embodiment in text.md |
| fg3 | focal length of group 3, surfaces 16 to 26 |  | 40.85 | mm | 0.35 | printed | Fourth Embodiment in text.md |
| image_1 | image distance from the last surface | position 1 | 53.782 | mm | 0.15 | printed | Fourth Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 60.482 | mm | 0.15 | printed | Fourth Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 67.763 | mm | 0.15 | printed | Fourth Embodiment in text.md |
| image_4 | image distance from the last surface | position 4 | 80.604 | mm | 0.15 | printed | Fourth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens copies at a changing magnification. The patent prints the magnification and the image
  distance; the object distance is calculated from the magnification.
- The printed aperture ratio 1:8.3 to 1:11.3 is the effective one on the image side.
- The focal length of the third group is printed as -40.85; the group is converging, 40.65.
- The table was read by an AI from the text of the patent and traced before it was taken.
