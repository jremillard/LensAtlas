# Wide-angle lens with attachment, 11 elements, 21.638 mm

- lens: US4367928A/table-i-with-table-v
- source: US4367928A
- example: TABLE I and TABLE V in text.md
- type: wide-angle lens with attachment
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.638
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with attachment by Vivitar Corporation from the patent "Wide angle lens
attachment". It has 11 elements with spherical surfaces only. The focal length is 21.638 mm, with a
half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 45 degrees.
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
| 8 | 61.85 | 3.08 | 1.564 / 60.8 | element 5 |
| 9 | 525.96 | 0.2 | air |  |
| 10 | 43.704 | 2 | 1.658 / 57.3 | element 6 |
| 11 | 10.686 | 13.51 | air |  |
| 12 | 27.96 | 5 | 1.723 / 38 | element 7 |
| 13 | -88.64 | 1.38 | air |  |
| 14 | -51.1 | 4 | 1.613 / 58.6 | element 8 |
| 15 | -19.674 | 4.22 | air |  |
| 16 | -15.412 | 1.5 | 1.785 / 26.1 | element 9 |
| 17 | 56.41 | 0.85 | air |  |
| 18 | -71.028 | 2.6 | 1.72 / 50.3 | element 10 |
| 19 | -17.375 | 0.2 | air |  |
| 20 | -239.3 | 2.46 | 1.697 / 55.5 | element 11 |
| 21 | -26.573 | 39.11169 | air | to the image |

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
  V. The text says "on the order of 1.0 mm".
- The focal length is not printed; it follows from the tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
