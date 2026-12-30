# Camera lens, 4 elements, 12 mm

- lens: US3989349A/table-4-eyepiece
- source: US3989349A
- example: Table IV, lenses C1 to C4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Karl Vockenhuber and Raimund Hauser from the patent "Reflex finder". It has 4
elements with spherical surfaces only. The focal length is 12 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.78 | 1.2 | 1.755 / 27.6 | element 1 |
| 2 | 19.78 | 0.5 | air |  |
| 3 | 24.17 | 4.5 | 1.658 / 50.9 | element 2 |
| 4 | -13.501 | 0.1 | air |  |
| 5 | 38.521 | 4.5 | 1.623 / 58.1 | element 3 |
| 6 | -38.521 | 0.1 | air |  |
| 7 | 19.174 | 3.6 | 1.623 / 58.1 | element 4 |
| 8 | infinity | 11.09368 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.048 | printed | Table IV, lenses C1 to C4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the wide-angle eyepiece of the viewfinder in Fig. 1A, in the direction of the light: the
  intermediate image lies 5.33 mm in front of surface 1. The other parts of the viewfinder are in
  the same table.
- The table was read by an AI from the text of the patent and traced before it was taken.
