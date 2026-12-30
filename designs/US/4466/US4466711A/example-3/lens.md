# Normal camera lens, 6 elements, 100 mm

- lens: US4466711A/example-3
- source: US4466711A
- example: EXAMPLE 3 in text.md
- type: normal camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A normal camera lens by Canon Kabushiki Kaisha from the patent "Gauss type lens". It has 6 elements
with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.25 | 7.9 | 1.7725 / 49.6 | element 1 |
| 2 | 188.58 | 0.29 | air |  |
| 3 | 44.09 | 7.41 | 1.65844 / 50.9 | element 2 |
| 4 | 65.52 | 3.53 | air |  |
| 5 | 110.6 | 1.93 | 1.68893 / 31.1 | element 3 |
| 6 | 29.76 | 25.16 | air |  |
| 7 | -28.76 | 2.57 | 1.74 / 28.3 | element 4 |
| 8 | -1439.63 | 8.99 | 1.8061 / 40.9 | element 5 |
| 9 | -38.77 | 0.29 | air |  |
| 10 | 256.88 | 8.05 | 1.72 / 43.7 | element 6 |
| 11 | -91.15 | 70.06581 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the glasses one after the other beside the first six surfaces. They belong to the
  six elements in order: surfaces 1, 3, 5, 7, 8 and 10. So read, the focal length comes out as
  printed, and so does the table of the paraxial ray.
- The diaphragm lies between the two inner concave surfaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
