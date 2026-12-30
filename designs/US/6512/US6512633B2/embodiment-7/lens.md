# Macro lens with image stabilizer, 7 elements, 40 mm

- lens: US6512633B2/embodiment-7
- source: US6512633B2
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 40.0
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Minolta for a 35 mm camera that reaches a picture as large as the object. A lens
group inside moves sideways to compensate the shaking of the hand. 7 elements, all surfaces
spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | magnification | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 40 | infinity | not given | 2.486 | 0.388 | 31.2759 |
| 2 | not given | 107.13 | -0.5 | 6.191 | 6.5 | 43.7693 |
| 3 | not given | 64.8428 | -1 | 6.81 | 16.03 | 52.4905 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.559 | 1.864 | 1.72000 / 50.31 | element 1 |
| 2 | -96.372 | 0.117 | air |  |
| 3 | 16.39 | 2.33 | 1.77250 / 49.77 | element 2 |
| 4 | 49.174 | 0.621 | air |  |
| 5 | 110.993 | 2.641 | 1.60342 / 38.01 | element 3 |
| 6 | 13.248 | d6 | air |  |
| 7 | infinity | 2.486 | air | stop |
| 8 | -11.707 | 2.019 | 1.67339 / 29.25 | element 4 |
| 9 | -40.328 | 2.68 | 1.71300 / 53.93 | element 5 |
| 10 | -15.2 | 0.117 | air |  |
| 11 | 207.65 | 2.563 | 1.77250 / 49.77 | element 6 |
| 12 | -37.081 | d12 | air |  |
| 13 | 25.091 | 1.398 | 1.51680 / 64.20 | element 7 |
| 14 | 21.175 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | table of embodiment 7 in text.md |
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
