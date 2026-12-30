# Macro lens with image stabilizer, 9 elements, 80 mm

- lens: US6512633B2/embodiment-8
- source: US6512633B2
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 80.0
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Minolta for a 35 mm camera that reaches a picture as large as the object. A lens
group inside moves sideways to compensate the shaking of the hand. 9 elements, all surfaces
spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | magnification | d8 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 80 | infinity | not given | 4 | 12.638 | 34.8091 |
| 2 | not given | 210.446 | -0.5 | 9.949 | 2.131 | 63.9789 |
| 3 | not given | 136.557 | -1 | 26.713 | 1.25 | 66.9757 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.412 | 2.56 | 1.51680 / 64.20 | element 1 |
| 2 | -147.889 | 0.12 | air |  |
| 3 | 39.486 | 4 | 1.51763 / 53.47 | element 2 |
| 4 | 550.264 | 0.12 | air |  |
| 5 | 17.405 | 4.4 | 1.69680 / 56.47 | element 3 |
| 6 | 63.806 | 0.5 | air |  |
| 7 | 69.054 | 2 | 1.74000 / 31.72 | element 4 |
| 8 | 13.417 | d8 | air |  |
| 9 | -95.604 | 2 | 1.69680 / 56.47 | element 5 |
| 10 | 30.082 | 1.5 | air |  |
| 11 | 21.065 | 2 | 1.84666 / 23.82 | element 6 |
| 12 | 22.976 | 3.2 | air |  |
| 13 | infinity | 3.76 | air | stop |
| 14 | -49.039 | 2.704 | 1.69680 / 56.47 | element 7 |
| 15 | -32.024 | d15 | air |  |
| 16 | -20.453 | 2.24 | 1.80741 / 31.59 | element 8 |
| 17 | -26.087 | 0.12 | air |  |
| 18 | 138.473 | 3.2 | 1.58913 / 61.11 | element 9 |
| 19 | -45.159 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | table of embodiment 8 in text.md |
| magnification_2 | magnification | position 2 | -0.5 | 1 | 0.002 | printed | text before the tables, text.md |
| magnification_3 | magnification | position 3 | -1 | 1 | 0.002 | printed | text before the tables, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 26.087 for the radius of surface 17. It is -26.087: only then the focal length
  is 80 mm and the near settings give the printed magnifications of -0.5 and -1.0.
- The near settings with their object distances and magnifications (-0.5 and -1.0) are told in the
  text. The table gives both to four digits.
- For compensation of hand shake a part of the second lens group moves sideways. The table gives the
  centered place.
- The table was read by an AI from the text of the patent and traced before it was taken.
