# Endoscope objective, 3 elements, 1.8 mm

- lens: US6905462B1/example-2
- source: US6905462B1
- example: Example 2 (Table 2) in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Endoscope image pickup optical
system". It has 3 elements with spherical surfaces only. The focal length is 1.8 mm, with a half
field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.83 |  |
| 2 | infinity | 0.1 | air |  |
| 3 | infinity | 0.4 | 1.883 / 40.76 | element 1 |
| 4 | 1 | 0.77 | air |  |
| 5 | 1.9 | 1.6 | 1.699 / 30.13 | element 2 |
| 6 | -1.97 | 0.23 | air |  |
| 7 | infinity | 1.6 | 1.514 / 75 |  |
| 8 | infinity | 1.84 | air |  |
| 9 | 4 | 1.74 | 1.883 / 40.76 | element 3 |
| 10 | infinity | 0.4 | 1.6127 / 58.72 |  |
| 11 | infinity | -0.06163429 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.0072 | printed | Example 2 (Table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table ends with the glass of the cover plate. Its flat rear face is not printed as a row of
  its own.
- The text prints no Abbe number for the first plate (index 1.83).
- The table was read by an AI from the text of the patent and traced before it was taken.
