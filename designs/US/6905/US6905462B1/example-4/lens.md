# Endoscope objective, 3 elements, 0.6629 mm

- lens: US6905462B1/example-4
- source: US6905462B1
- example: Example 4 (Table 4) in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.6629
- half_field_deg: 73
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Endoscope image pickup optical
system". It has 3 elements with spherical surfaces only. The focal length is 0.6629 mm, with a half
field of 73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 73 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.19 | 1.7692 / 71.8 | element 1 |
| 2 | 0.47 | 0.284 | air |  |
| 3 | infinity | 0.19 | 1.51633 / 64.14 |  |
| 4 | infinity | 0.07 | air |  |
| 5 | 0.98 | 0.7 | 1.69895 / 30.13 | element 2 |
| 6 | -0.98 | 0.15 | air |  |
| 7 | infinity | 0.75 | 1.514 / 75 |  |
| 8 | infinity | 0.475 | air |  |
| 9 | 1.43 | 0.78 | 1.883 / 40.76 | element 3 |
| 10 | infinity | 0.2 | 1.61272 / 58.72 |  |
| 11 | infinity | -0.009941004 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.6629 | mm | 0.00265 | printed | Example 4 (Table 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table ends with the glass of the cover plate. Its flat rear face is not printed as a row of
  its own.
- The table was read by an AI from the text of the patent and traced before it was taken.
