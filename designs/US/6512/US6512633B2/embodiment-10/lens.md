# Macro lens with image stabilizer, 9 elements, 80 mm

- lens: US6512633B2/embodiment-10
- source: US6512633B2
- example: Embodiment 10, in text.md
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
| 1 | 80 | infinity | not given | 4 | 17.028 | 34.7939 |
| 2 | not given | 211.18 | -0.5 | 15.413 | 12.15 | 52.9128 |
| 3 | not given | 131.806 | -1 | 25.531 | 1.25 | 75.7572 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1613.632 | 2.56 | 1.51823 / 58.96 | element 1 |
| 2 | -110.436 | 0.12 | air |  |
| 3 | 37.306 | 4 | 1.69100 / 54.75 | element 2 |
| 4 | 251.068 | 0.12 | air |  |
| 5 | 19.099 | 4.4 | 1.69100 / 54.75 | element 3 |
| 6 | 82.55 | 0.248 | air |  |
| 7 | 90.814 | 2 | 1.74000 / 31.72 | element 4 |
| 8 | 14.803 | d8 | air |  |
| 9 | -253.693 | 2 | 1.69680 / 56.47 | element 5 |
| 10 | 35.206 | 1.5 | air |  |
| 11 | 22.956 | 2 | 1.71736 / 29.42 | element 6 |
| 12 | 24.469 | 3.2 | air |  |
| 13 | infinity | 3.76 | air | stop |
| 14 | -28.577 | 2.704 | 1.83400 / 37.05 | element 7 |
| 15 | -26.963 | d15 | air |  |
| 16 | -17.856 | 2.24 | 1.80741 / 31.59 | element 8 |
| 17 | -22.026 | 0.12 | air |  |
| 18 | 142.052 | 3.2 | 1.58913 / 61.11 | element 9 |
| 19 | -42.091 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | table of embodiment 10 in text.md |
| magnification_2 | magnification | position 2 | -0.5 | 1 | 0.002 | printed | text before the tables, text.md |
| magnification_3 | magnification | position 3 | -1 | 1 | 0.002 | printed | text before the tables, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near settings with their object distances and magnifications (-0.5 and -1.0) are told in the
  text. The table gives both to four digits.
- For compensation of hand shake a part of the second lens group moves sideways. The table gives the
  centered place.
- The table was read by an AI from the text of the patent and traced before it was taken.
