# Afocal attachment, 3 elements, angular magnification 1.4

- lens: US4929068A/numerical-example-2
- source: US4929068A
- example: Numerical Example 2 in text.md
- type: afocal attachment
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An afocal attachment by Canon Kabushiki Kaisha from the patent "Conversion lens". It has 3 elements
with spherical surfaces only. The angular magnification is 1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0012 | 0.1 | 1.51633 / 64.1 | element 1 |
| 2 | 5.5967 | 0.0015 | air |  |
| 3 | 1.65 | 0.4719 | 1.49171 / 57.4 | element 2 |
| 4 | 3.65 | 0.03 | air |  |
| 5 | -4.8439 | 0.02 | 1.58267 / 46.4 | element 3 |
| 6 | 0.7883 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 1.4 |  | 0.0084 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the sizes in a unit of its own, about 1 for the front lens radius; the numbers
  are entered as mm. A real converter is several ten times larger.
- This is an attachment in front of another lens: parallel light comes in and leaves parallel. The
  angular magnification is the one printed as "Afocal Magnification".
- D 3 is printed as 1.4719. With 0.4719 the printed ratio D/L = 0.757 and the printed magnification
  1.40 come out (4.31 with 1.4719). 0.4719 is used.
- With the printed numbers the light leaves parallel for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
