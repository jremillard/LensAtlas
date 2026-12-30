# Wide converter for a cinema projector, 5 elements, 0.79x

- lens: US8007116B2/example
- source: US8007116B2
- example: Detailed Example of the Converter Lens 4 in text.md
- type: afocal lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- magnification: 0.78904
- wavelength_um: 0.5876
- reading: AI

## Description

A wide converter by Konica Minolta. It is set in front of the projection lens of a digital cinema
projector and shortens its focal length to 0.79 times. It has 5 elements with spherical surfaces
only. Light from far away leaves it as parallel light. The rows run from the screen side to the
projection lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 242.1202 | 8.88889 | 1.51872 / 64.2 | element 1 |
| 2 | 107.6192 | 34.1304 | air |  |
| 3 | -685.1896 | 9.5 | 1.7469 / 49.22 | element 2 |
| 4 | 685.1896 | 3.17144 | air |  |
| 5 | 170.5914 | 30.3188 | 1.58481 / 40.89 | element 3 |
| 6 | -256.0511 | 20.3416 | air |  |
| 7 | -130.565 | 10 | 1.74794 / 44.9 | element 4 |
| 8 | 437.1546 | 3 | air |  |
| 9 | 402.5814 | 31.674 | 1.51872 / 64.2 | element 5 |
| 10 | -122.4312 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification |  | 0.78904 |  | 0.003 | printed | Detailed Example of the Converter Lens 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Space d2: the text prints 234.1304, the "2" of the lens group mark is stuck to the number, as in
  the Abbe numbers (164.20, 249.22, 340.89, 444.90, 564.20 for lenses 1 to 5). Used are 34.1304 and
  64.20, 49.22, 40.89, 44.90, 64.20. With them the lens is afocal, as the patent says, and the
  angular magnification is 0.789 as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
