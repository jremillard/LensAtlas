# Wide-angle lens with attachment, 10 elements, 27.105 mm

- lens: US4367928A/table-i-with-table-vi
- source: US4367928A
- example: TABLE I and TABLE VI in text.md
- type: wide-angle lens with attachment
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.105
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with attachment by Vivitar Corporation from the patent "Wide angle lens
attachment". It has 10 elements with spherical surfaces only. The focal length is 27.105 mm, with a
half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.609 | 3 | 1.8061 / 40.74 | element 1 |
| 2 | 23.594 | 7.43 | air |  |
| 3 | 74.332 | 4.6 | 1.8052 / 25.46 | element 2 |
| 4 | -175.707 | 2 | 1.72 / 50.34 | element 3 |
| 5 | 37.399 | 1.74 | air |  |
| 6 | 24.504 | 9.34 | 1.5168 / 64.2 | element 4 |
| 7 | -100.06 | 1 | air |  |
| 8 | 171 | 2.5 | 1.607 / 56.7 | element 5 |
| 9 | 13.603 | 7.22 | air |  |
| 10 | 26.71 | 4 | 1.72 / 50.3 | element 6 |
| 11 | -246.68 | 5.32 | air |  |
| 12 | 44.448 | 5.5 | 1.617 / 53.9 | element 7 |
| 13 | -26.718 | 4.78 | air |  |
| 14 | -17.288 | 1.5 | 1.785 / 26.1 | element 8 |
| 15 | 51.1 | 1.31 | air |  |
| 16 | -35.1 | 2.46 | 1.72 / 50.3 | element 9 |
| 17 | -16.708 | 0.2 | air |  |
| 18 | -81.42 | 2.2 | 1.762 / 40.3 | element 10 |
| 19 | -27.96 | 39.78484 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg2 | focal length of the doublet, surfaces 3 to 5 |  | -139.47 | mm | 0.9 | printed | TABLE VII in text.md |
| fg3 | focal length of the last element of the attachment, surfaces 6 and 7 |  | 39.08 | mm | 0.3 | printed | TABLE VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The attachment lens of table I (surfaces 1 to 7) stands 1 mm in front of the prime lens of table
  VI. The text says "on the order of 1.0 mm".
- The focal length is not printed; it follows from the tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
