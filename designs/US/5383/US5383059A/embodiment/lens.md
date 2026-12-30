# Lens for a film scanner or microfilm projector that focuses at a constant magnification of 1/18

- lens: US5383059A/embodiment
- source: US5383059A
- example: Table 1 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 43.148 to 44.649
- magnification: -1/18
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta Co., Ltd. from the patent "Nonvariable transverse magnification
focussing method and lens systems". It has 8 elements with spherical surfaces only. The focal length
is 43.148 to 44.649 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0 behind surface 12, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d4 | d14 | d16 |
|---|---|---|---|---|---|
| 1 | 44.649 | 846.02 | 2.05 | 22.796 | 0.07943915 |
| 2 | 43.148 | 816.32 | 2.691 | 21.877 | 0.08060272 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -178.168 | 1 | 1.78831 / 47.32 | element 1 |
| 2 | 15.006 | 1.6 | air |  |
| 3 | 16.244 | 2.7 | 1.683 / 31.52 | element 2 |
| 4 | 50.962 | d4 | air |  |
| 5 | 18.26 | 2.2 | 1.67003 / 47.15 | element 3 |
| 6 | 288.268 | 0.4 | air |  |
| 7 | 10.96 | 2.5 | 1.72 / 52.14 | element 4 |
| 8 | 23.753 | 0.55 | air |  |
| 9 | 701.399 | 2.2 | 1.80518 / 25.43 | element 5 |
| 10 | 9.248 | 2.5 | air |  |
| 11 | 18.96 | 2.8 | 1.56567 / 43.02 | element 6 |
| 12 | -23.961 | 13.5 | air |  |
| 13 | -13.376 | 1.7 | 1.4931 / 83.58 | element 7 |
| 14 | -24.209 | d14 | air |  |
| 15 | infinity | 3 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of the first group | surfaces 1 to 4 alone | -38.469 | mm | 0.01 | printed | text behind table 1 |
| f2 | focal length of the second group | surfaces 5 to 14 alone | 21.394 | mm | 0.01 | printed | text behind table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification -1/18 (-0.05556) but not the object distance. It is calculated
  here from the table; the image then lies at the rear face of the film holder at both positions,
  and the two object distances differ by 29.7 mm (printed: a = 30).
- Surfaces 15 and 16 are the plate of the film holder.
- The table was read by an AI from the text of the patent and traced before it was taken.
