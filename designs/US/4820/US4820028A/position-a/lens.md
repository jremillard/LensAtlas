# Zoom lens with an elastic lens that keeps the focus, wide end, f = 1.01

- lens: US4820028A/position-a
- source: US4820028A
- example: FIG. 4, Tables 1 and 2, position a, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A six times zoom lens by Canon for video cameras. Only one group moves. Behind it sits a lens of
silicone rubber with one free face. A ring of piezo elements squeezes the rubber, so this face
changes its curve. That keeps the picture sharp while zooming and also sets the focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say for which wavelength the index holds. The d line is taken here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.041 | 0.235 | 1.805 |  |
| 2 | 4.214 | 0.883 | 1.516 |  |
| 3 | -14.61 | 0.013 | air |  |
| 4 | 4 | 0.541 | 1.603 |  |
| 5 | 25.089 | 0.094 | air |  |
| 6 | 18.52 | 0.106 | 1.773 |  |
| 7 | 1.623 | 0.387 | air |  |
| 8 | -2.015 | 0.097 | 1.697 |  |
| 9 | 2.015 | 0.284 | 1.847 |  |
| 10 | -37.466 | 3.048 | air |  |
| 11 | -1.992 | 0.047 | 1.565 | elastic element, its radius changes |
| 12 | infinity | 0.04 | 1.697 | glass plate of the elastic element |
| 13 | -19.477 | 0.384 | air |  |
| 14 | 12.026 | 0.417 | 1.697 |  |
| 15 | -2.363 | 0.097 | air |  |
| 16 | 2.452 | 0.417 | 1.564 |  |
| 17 | -7.619 | 0.146 | air |  |
| 18 | -2.626 | 0.113 | 1.847 |  |
| 19 | -19.095 | 0.013 | air |  |
| 20 | 1.511 | 0.532 | 1.603 |  |
| 21 | -36.047 | 0.829 | air |  |
| 22 | -2.711 | 0.071 | 1.834 |  |
| 23 | 0.949 | 0.245 | air |  |
| 24 | 3.31 | 0.248 | 1.516 |  |
| 25 | -2.109 | 0.013 | air |  |
| 26 | 1.221 | 0.47 | 1.516 |  |
| 27 | -4.062 | 0.532 | air |  |
| 28 | infinity | 0.532 | 1.516 | glass block |
| 29 | infinity | 0 | air |  |

Materials are the index alone. The patent prints no Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.01 | mm | 0.00404 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One of three positions. The radius of surface 11 is -1.992 here. The three positions are three
  files, because a radius changes and not only distances.
- For an object 90 mm in front of the first surface the same position needs a radius of -2.006
  (Table 3).
- The index of the elastic element is printed as 1.410. With it the picture lies 0.4 to 0.5 mm in
  front of the end of the glass block at all positions and the focal lengths are 1 % too long. With
  1.565 the picture lies on the back of the block within 0.006 mm for all six radii of Tables 2 and
  3, as the text demands ("lens back to zero"). So 1.565 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
