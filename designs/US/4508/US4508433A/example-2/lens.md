# Macro telephoto lens, 8 elements, 92.71 mm

- lens: US4508433A/example-2
- source: US4508433A
- example: EXAMPLE 2 in text.md
- type: macro telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 92.71
- wavelength_um: 0.5876
- reading: AI

## Description

A macro telephoto lens by Canon Kabushiki Kaisha from the patent "Telephoto objective". It has 8
elements with spherical surfaces only. The focal length is 92.71 mm. The table gives 1 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 7. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | F-number | d6 | d11 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 92.71 | -0.5 | 266.29896 | not given | 23.4562 | 8.0482 | 84.36332 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.061 | 4 | 1.618 / 63.4 | element 1 |
| 2 | -59.869 | 2.054 | air |  |
| 3 | -50.082 | 1.4 | 1.76182 / 26.6 | element 2 |
| 4 | -285.675 | 0.25 | air |  |
| 5 | 68.51 | 3 | 1.618 / 63.4 | element 3 |
| 6 | -185.718 | d6 | air |  |
| 7 | -52.534 | 1.25 | 1.49388 / 66.1 | element 4 |
| 8 | 51.928 | 1.868 | air |  |
| 9 | -69.542 | 2.25 | 1.80518 / 25.4 | element 5 |
| 10 | -23.953 | 1.25 | 1.60311 / 60.7 | element 6 |
| 11 | 60.351 | d11 | air |  |
| 12 | 184.454 | 1.25 | 1.80518 / 25.4 | element 7 |
| 13 | 31.489 | 5 | 1.7725 / 49.6 | element 8 |
| 14 | -49.163 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -0.5 |  | 0.002 | printed | EXAMPLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm between the two movable groups, in the space behind surface 6. It
  keeps its distance from the film. Its place is not printed.
- The table prints the spaces D6 and D11 only for the magnification of 0.5, so only this position is
  given here. The object and image distances are calculated from the printed magnification.
- At infinity the focal length is 100, F/4, with an image angle of 12.35 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
