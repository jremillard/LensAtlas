# Anamorphic attachment for film projection, 1.33 times

- lens: US5184880A/example-2
- source: US5184880A
- example: Embodiment Example 2, in text.md
- type: anamorphic converter
- elements: 8
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

Cylinder lenses in front of an ordinary lens squeeze a wide picture onto normal film, or spread it
again on the screen. The two groups work in crossed directions, and two spaces move for focusing. By
Isco.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for light of 546.1 nm.
- Cylinder: the radius cell gives the radius in the y-z plane and in the x-z plane.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | y: 299.799, x: infinity | 21.906 | 1.71616 | LaK 8 |
| 2 | y: -253.935, x: infinity | 4.529 | 1.72311 | SF 1 |
| 3 | infinity | 6.5 | air |  |
| 4 | infinity | 17.556 | 1.72311 | SF 1 |
| 5 | y: -243.608, x: infinity | 3.608 | 1.71616 | LaK 8 |
| 6 | y: 297.511, x: infinity | 14.977 | air |  |
| 7 | y: infinity, x: -477.5 | 9.085 | 1.71616 | LaK 8 |
| 8 | y: infinity, x: 331.901 | 14.086 | 1.72311 | SF 1 |
| 9 | 5088.33 | 96.719 | air |  |
| 10 | infinity | 8.517 | 1.72311 | SF 1 |
| 11 | y: infinity, x: 408.12 | 13.791 | 1.71616 | LaK 8 |
| 12 | y: infinity, x: -502.661 | 100 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| anamorphic_ratio | focal length in y divided by the focal length in x, with any basic lens |  | 1.3196 |  | 0.005 | printed | list before the table, 137.38 / 104.11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Cylinder lenses act only in one direction. Here y is the direction of the first group, x that of
  the second. The second focal length is printed as Fx, the first as Fy.
- The table of the patent prints the spaces after surfaces 3 and 9 for a near object. Here the
  printed values for infinity are used.
- The patent prints the index at three wavelengths; the first one is used here.
- The table prints 1.70962 as first index of surface 7. The glass LaK 8 has 1.71616 there in all
  other rows.
- The printed ratio of the two focal lengths, 137.38/104.11 = 1.3196, comes out as 1.3188. With the
  printed basic lens of 123.27 both focal lengths come out 1.2 % shorter than printed; the basic
  lens itself is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
