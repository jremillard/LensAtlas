# Zoom beam expander with cylinder lenses for a laser printer

- lens: US4390235A/example-4
- source: US4390235A
- example: Example 4, in text.md
- type: laser beam expander
- elements: 4
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.85
- reading: AI

## Description

A zoom system by Canon that widens parallel laser beams 3 to 9 times in one direction only, so its
lenses are cylinders. It stands in a printer that writes several lines at once. With the widening
the angle between the beams gets smaller, and so does the distance of the lines on the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 850 nm, the wavelength of the laser. The Abbe number is at the d line.
- All surfaces are cylinders: y: is the direction with power (y-z), x: the one without (x-z).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a choice.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 1/3 | 22.22 | 28.268 |
| 2 | 1/6 | 16.862 | 29.108 |
| 3 | 1/9 | 11.505 | 29.388 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | cylinder | y: -25.391, x: infinity | 3 | 1.50938 / 64.15 |  |
| 2 | cylinder | y: -9.876, x: infinity | d2 | air |  |
| 3 | cylinder | y: -4.107, x: infinity | 2 | 1.78173 / 25.43 |  |
| 4 | cylinder | y: 6.636, x: infinity | d4 | air |  |
| 5 | cylinder | y: 196.208, x: infinity | 5 | 1.78173 / 25.43 |  |
| 6 | cylinder | y: 21.393, x: infinity | 3.347 | air |  |
| 7 | cylinder | y: 37.269, x: infinity | 6.656 | 1.54029 / 62.83 |  |
| 8 | cylinder | y: -17.394, x: infinity | 10 | air |  |

Materials are index at 850 nm / Abbe number at the d line. The patent also gives the indexes at
632.8 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_1 | angular magnification in the y direction | position 1 | 0.333333 |  | 0.00133 | printed | table of the variable distances |
| angular_2 | angular magnification in the y direction | position 2 | 0.166667 |  | 0.00067 | printed | table of the variable distances |
| angular_3 | angular magnification in the y direction | position 3 | 0.111111 |  | 0.00044 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that this zoom lens has power only in the direction across the scanned line. So the
  surfaces are cylinders, although the table does not say so again.
- The angular magnification is the angle of the light behind the lens divided by the one in front.
  The beam becomes wider by one over this number.
- The last thickness is a choice; the light is parallel there.
- The table was read by an AI from the text of the patent and traced before it was taken.
