# Endoscope objective, 3 elements, 1.539 mm

- lens: US6905462B1/example-3
- source: US6905462B1
- example: Example 3 (Table 3) in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.539
- half_field_deg: 59.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Endoscope image pickup optical
system". It has 3 elements with spherical surfaces only. The focal length is 1.539 mm, with a half
field of 59.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 59.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.7692 / 71.8 | element 1 |
| 2 | 1 | 0.6 | air |  |
| 3 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 4 | infinity | 0.14 | air |  |
| 5 | 2.1 | 1.3 | 1.69895 / 30.13 | element 2 |
| 6 | -2.1 | 0.33 | air |  |
| 7 | infinity | 1.6 | 1.514 / 75 |  |
| 8 | infinity | 1.32 | air |  |
| 9 | 3.072 | 1.68 | 1.883 / 40.76 | element 3 |
| 10 | infinity | 0.4 | 1.61272 / 58.72 |  |
| 11 | infinity | -0.1022716 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.539 | mm | 0.00616 | printed | Example 3 (Table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table ends with the glass of the cover plate. Its flat rear face is not printed as a row of
  its own.
- The table was read by an AI from the text of the patent and traced before it was taken.
