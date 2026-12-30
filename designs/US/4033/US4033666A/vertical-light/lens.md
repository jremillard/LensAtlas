# US4033666A: illuminator for light from above

- lens: US4033666A/vertical-light
- source: US4033666A
- example: Table VI, in text.md
- type: microscope illuminator
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A prism, two lenses that make the light of the lamp filament parallel, and two more lenses throw the
filament onto the aperture diaphragm. A cemented lens behind the field iris images it again near the
back of the objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 5.5 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.25. The patent does not print one.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12 | 1.69963 / 34.67 | prism |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 2.5 | 1.58904 / 61.23 |  |
| 4 | -12.576 | 12 | air |  |
| 5 | infinity | 2.5 | 1.58904 / 61.23 |  |
| 6 | -32.6255 | 140.8 | air |  |
| 7 | 108.583 | 5 | 1.52300 / 58.60 |  |
| 8 | -108.583 | 94.04 | air |  |
| 9 | 39.051 | 3.5 | 1.52300 / 58.60 |  |
| 10 | infinity | 5.16 | air |  |
| 11 | infinity | 54 | air | aperture diaphragm, stop |
| 12 | infinity | 45.5 | air | field iris |
| 13 | 75.7 | 2.5 | 1.78600 / 25.52 |  |
| 14 | 39.051 | 5 | 1.58904 / 61.23 |  |
| 15 | -39.051 | 89 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_diaphragm | distance of the first filament image behind surface 10 | the diaphragm stands there | 5.16 | mm | 0.7 | printed | table, S206 |
| image | distance of the second filament image behind surface 15 | to the shoulder of the objective | 89 | mm | 8 | printed | table, S209; the text says near the shoulder |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: R206 is printed as 108.583 in Table VI. Table V has the minus sign (-11.2289 Q), Table
  VI of US4113344A, a second patent with the same tables, has it too, and so does this file.
- S205 is printed as S209 = 94.04 in Table VI. Table V has S205 = 9.7248 Q, which is 94.04 mm.
- The first element is a prism. It is written as a block of glass with the length of the light path.
- The table was read by an AI from the text of the patent and traced before it was taken.
