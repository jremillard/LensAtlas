# Camera lens, 4 elements, 7.316 mm

- lens: US6905462B1/example-1
- source: US6905462B1
- example: Example 1 (Table 1) in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.316
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Endoscope image pickup optical system". It has
4 elements with spherical surfaces only. The focal length is 7.316 mm, with a half field of 21
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24 | 1.6 | 1.7692 / 71.8 | element 1 |
| 2 | 5 | 9.85 | air |  |
| 3 | 7 | 3.2 | 1.43875 / 94.99 | element 2 |
| 4 | -11 | 0.33 | air |  |
| 5 | 7 | 3.006 | 1.51633 / 64.14 | element 3 |
| 6 | -14 | 1.988 | 1.883 / 40.76 | element 4 |
| 7 | 16 | 1.2 | air |  |
| 8 | infinity | 0.913 | 1.744 / 44.78 |  |
| 9 | infinity | 1.615 | 1.51633 / 64.14 |  |
| 10 | infinity | 1.254 | 1.744 / 44.78 |  |
| 11 | infinity | 0.926 | 1.744 / 44.78 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 14 | infinity | 4.805594 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.316 | mm | 0.0293 | printed | Example 1 (Table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 3.5 behind the last surface; the paraxial focus lies 4.81 behind it. The text
  does not explain the difference. The table gives f = 7.327 instead of the printed 7.316.
- The table was read by an AI from the text of the patent and traced before it was taken.
