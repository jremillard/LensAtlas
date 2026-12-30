# Anamorphic attachment with a basic lens, 2 times

- lens: US5184880A/example-3
- source: US5184880A
- example: Embodiment Example 3, in text.md
- type: anamorphic converter
- elements: 9
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Cylinder lenses in front of an ordinary lens squeeze a wide picture onto normal film, or spread it
again on the screen. The two groups work in crossed directions, and two spaces move for focusing. By
Isco.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Cylinder: the radius cell gives the radius in the y-z plane and in the x-z plane.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | y: 394.285, x: infinity | 15.291 | 1.78831 | LaF N21 |
| 2 | y: -331.901, x: infinity | 6.116 | 1.78472 | SF 11 |
| 3 | y: infinity, x: infinity | 96.425 | air |  |
| 4 | y: infinity, x: infinity | 10.92 | 1.78472 | SF 11 |
| 5 | y: -257.733, x: infinity | 4.16 | 1.78831 | LaF N21 |
| 6 | y: 313.35, x: infinity | 4.6 | air |  |
| 7 | y: infinity, x: -140.753 | 4.255 | 1.78831 | LaF N21 |
| 8 | y: infinity, x: 60.706 | 10.5 | 1.78472 | SF 11 |
| 9 | y: infinity, x: 285.948 | 57.78 | air |  |
| 10 | y: infinity, x: infinity | 3.255 | 1.78472 | SF 11 |
| 11 | y: infinity, x: 107.283 | 7.44 | 1.78831 | LaF N21 |
| 12 | y: infinity, x: -145.001 | 49.8 | air |  |
| 13 | 51.68 | 18.9 | 1.51680 | BK 7 |
| 14 | infinity | 86.56936 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_y | focal length in y |  | 131 | mm | 0.52 | printed | list before the table (Fy) |
| f_x | focal length in x |  | 62.71 | mm | 0.25 | printed | list before the table (Fx) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Cylinder lenses act only in one direction. Here y is the direction of the first group, x that of
  the second. The second focal length is printed as Fx, the first as Fy.
- The table of the patent prints the spaces after surfaces 3 and 9 for a near object. Here the
  printed values for infinity are used.
- The patent prints the index at three wavelengths; the first one is used here.
- Surfaces 13 and 14 stand for the basic lens of 100 mm, a single lens here.
- The table was read by an AI from the text of the patent and traced before it was taken.
