# Wide-angle lens, 7 elements, 28 mm

- lens: US4367928A/table-v
- source: US4367928A
- example: TABLE V in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Vivitar Corporation from the patent "Wide angle lens attachment". It has 7
elements with spherical surfaces only. The focal length is 28 mm, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.85 | 3.08 | 1.564 / 60.8 | element 1 |
| 2 | 525.96 | 0.2 | air |  |
| 3 | 43.704 | 2 | 1.658 / 57.3 | element 2 |
| 4 | 10.686 | 13.51 | air |  |
| 5 | 27.96 | 5 | 1.723 / 38 | element 3 |
| 6 | -88.64 | 1.38 | air |  |
| 7 | -51.1 | 4 | 1.613 / 58.6 | element 4 |
| 8 | -19.674 | 4.22 | air |  |
| 9 | -15.412 | 1.5 | 1.785 / 26.1 | element 5 |
| 10 | 56.41 | 0.85 | air |  |
| 11 | -71.028 | 2.6 | 1.72 / 50.3 | element 6 |
| 12 | -17.375 | 0.2 | air |  |
| 13 | -239.3 | 2.46 | 1.697 / 55.5 | element 7 |
| 14 | -26.573 | 39.03919 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | TABLE V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the prime lens for the attachment lenses of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
