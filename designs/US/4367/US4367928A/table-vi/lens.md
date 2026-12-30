# Wide-angle lens, 6 elements, 35 mm

- lens: US4367928A/table-vi
- source: US4367928A
- example: TABLE VI in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Vivitar Corporation from the patent "Wide angle lens attachment". It has 6
elements with spherical surfaces only. The focal length is 35 mm, with a half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171 | 2.5 | 1.607 / 56.7 | element 1 |
| 2 | 13.603 | 7.22 | air |  |
| 3 | 26.71 | 4 | 1.72 / 50.3 | element 2 |
| 4 | -246.68 | 5.32 | air |  |
| 5 | 44.448 | 5.5 | 1.617 / 53.9 | element 3 |
| 6 | -26.718 | 4.78 | air |  |
| 7 | -17.288 | 1.5 | 1.785 / 26.1 | element 4 |
| 8 | 51.1 | 1.31 | air |  |
| 9 | -35.1 | 2.46 | 1.72 / 50.3 | element 5 |
| 10 | -16.708 | 0.2 | air |  |
| 11 | -81.42 | 2.2 | 1.762 / 40.3 | element 6 |
| 12 | -27.96 | 39.67118 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | TABLE VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the prime lens for the attachment lenses of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
