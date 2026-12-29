# Anamorphic projector lens that widens the picture 1.52 times, 71.42 by 47.13 mm, F/3

- lens: US6512636B2/example-1
- source: US6512636B2
- example: Example 1, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 47.13
- f_number: 3
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for digital cinema, by Schneider Kreuznach. The picture chip is less wide than a cinema
screen, so the lens makes the picture wider but not higher. Cylinder lenses in front of a normal
round projection lens do this, and one weak cylinder lens behind it keeps the picture flat.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Where a surface has two radii, y: is the one in the horizontal section of the patent (y-z plane) and
  x: the one in the vertical section (x-z plane).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | cylinder | y: -151.881, x: infinity | 4.8 | 1.6251/52.86 |  |
| 2 | cylinder | y: 40, x: infinity | 13 | 1.6206/36.37 |  |
| 3 | cylinder | y: 245.25, x: infinity | 53.33 | air |  |
| 4 | sphere | infinity | 4.4 | 1.6241/36.11 |  |
| 5 | cylinder | y: 101.25, x: infinity | 11.2 | 1.6229/60.06 |  |
| 6 | cylinder | y: -137.505, x: infinity | 4.3 | air |  |
| 7 | sphere | 79.052 | 4.44 | 1.8040/42.00 |  |
| 8 | sphere | 428.175 | 17.2 | air |  |
| 9 | sphere | 41.253 | 2.9 | 1.7584/52.10 |  |
| 10 | sphere | 20.235 | 35.18 | air |  |
| 11 | sphere | -42.123 | 23.1 | 1.5945/68.00 |  |
| 12 | sphere | -34.892 | 11.17 | air |  |
| 13 | sphere | -304.558 | 3.95 | 1.7617/27.37 |  |
| 14 | sphere | 115.937 | 2.97 | air |  |
| 15 | sphere | 908.371 | 6.92 | 1.5945/68.00 |  |
| 16 | sphere | -82.687 | 0.8 | air |  |
| 17 | sphere | 90.233 | 9.88 | 1.5945/68.00 |  |
| 18 | sphere | -168.256 | 0.2 | air |  |
| 19 | cylinder | y: infinity, x: 151.881 | 4.5 | 1.5187/63.96 |  |
| 20 | cylinder | y: infinity, x: 137.505 | 15 | air |  |
| 21 | sphere | infinity | 102.5 | 1.5187/63.96 |  |
| 22 | sphere | infinity | 3 | 1.5105/60.98 |  |
| 23 | sphere | infinity | 3.431296 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the horizontal section | y-z plane | 47.13 | mm | 0.189 | printed | table |

## Printed but not compared

- Focal length 71.42 in the vertical section: compared in the notes.

## Notes

- Misprint: the patent prints the index 1.6521 for the first lens. Two digits are swapped: 1.6251 at
  the e line with Abbe number 52.9 is the glass SSK2, and with it the horizontal focal length is
  47.14 (printed 47.13), and the horizontal picture lies where the vertical one is. With 1.6521 the
  focal length is 44.4.
- Vertical section: focal length printed 71.42, calculated 71.41. The picture lies 3.42 behind the
  last surface for a far screen, and 3.43 in the horizontal section.
- The patent prints 0 for the distance from the last surface to the picture. The calculated distance
  is about 3.4; perhaps the "15." of surface 20 has lost its other digits.
- Surfaces 1 to 6 work only in the horizontal section and widen the picture. Surfaces 19 and 20 work
  only in the vertical section. Surfaces 7 to 18 are the round projection lens, 21 to 23 the prism
  and the cover glass of the chip.
- The table was read by an AI from the text of the patent and traced before it was taken.
