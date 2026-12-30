# Normal camera lens, 6 elements, 100 mm

- lens: US4466711A/example-1
- source: US4466711A
- example: EXAMPLE 1 in text.md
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
| 1 | 48.7 | 8.87 | 1.66672 / 48.3 | element 1 |
| 2 | 213.43 | 0.29 | air |  |
| 3 | 40.8 | 8.08 | 1.65844 / 50.9 | element 2 |
| 4 | 66.44 | 1.68 | air |  |
| 5 | 113.72 | 1.93 | 1.68893 / 31.1 | element 3 |
| 6 | 27.99 | 22.62 | air |  |
| 7 | -29.84 | 1.48 | 1.68893 / 31.1 | element 4 |
| 8 | 645.53 | 10.82 | 1.8061 / 40.9 | element 5 |
| 9 | -42.09 | 0.29 | air |  |
| 10 | 297.54 | 7.36 | 1.6935 / 53.2 | element 6 |
| 11 | -93.82 | 70.14315 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the glasses one after the other beside the first six surfaces. They belong to the
  six elements in order: surfaces 1, 3, 5, 7, 8 and 10. So read, the focal length comes out as
  printed, and so does the table of the paraxial ray.
- The diaphragm lies between the two inner concave surfaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
