# Zoom relay lens for a head-worn display, 0.5 to 1 times

- lens: US6188521B1/embodiment-1
- source: US6188521B1
- example: First optical system of the present embodiment in text.md
- type: relay lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- magnification: 0.5 to 1
- wavelength_um: 0.5876
- reading: AI

## Description

The first part of a head-worn display by Canon: it makes a picture of the small display inside the
headset, in the same size or half as large, so that the wearer can choose the size of the picture in
the view. Two equal lens groups of five faces each move between two field lenses. The second part, a
relay lens and half-transparent mirrors, has no table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.667 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | magnification | d2 | d10 | d18 | d20 |
|---|---|---|---|---|---|
| 1 | 1 | 20.13 | 7.33 | 20.13 | 0.6631 |
| 2 | 0.5 | 33.29 | 0.76 | 13.55 | 0.6626 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.92 | 1.60311 / 60.7 | field lens at the display |
| 2 | -28.949 | d2 | air |  |
| 3 | -5.368 | 2.4 | 1.64769 / 33.8 |  |
| 4 | -6.268 | 0.1 | air |  |
| 5 | 7.847 | 1.96 | 1.7725 / 49.6 |  |
| 6 | -21.342 | 0.16 | air |  |
| 7 | -15.623 | 0.67 | 1.64769 / 33.8 |  |
| 8 | 5.669 | 0.44 | air |  |
| 9 | 8.438 | 0.95 | 1.7725 / 49.6 |  |
| 10 | 14.849 | d10 | air |  |
| 11 | -14.849 | 0.95 | 1.7725 / 49.6 |  |
| 12 | -8.438 | 0.44 | air |  |
| 13 | -5.669 | 0.67 | 1.64769 / 33.8 |  |
| 14 | 15.623 | 0.16 | air |  |
| 15 | 21.342 | 1.96 | 1.7725 / 49.6 |  |
| 16 | -7.847 | 0.1 | air |  |
| 17 | 6.268 | 2.4 | 1.64769 / 33.8 |  |
| 18 | 5.368 | d18 | air |  |
| 19 | 28.949 | 1.92 | 1.60311 / 60.7 | field lens at the picture |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification, absolute value | position 1 | 1 |  | 0.004 | printed | image magnification, table of the variable gaps |
| magnification_2 | magnification, absolute value | position 2 | 0.5 |  | 0.002 | printed | image magnification, table of the variable gaps |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the display from surface 1 is not printed. With 0.667 mm the picture lies as far
  behind the last surface at the magnification 1, as the symmetry of the lens asks, and it stays
  there within 0.02 mm at the magnification 0.5.
- The patent prints an effective F-number of 2.8 at the magnification 1 and none at 0.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
