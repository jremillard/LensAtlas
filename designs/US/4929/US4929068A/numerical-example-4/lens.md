# Afocal attachment, 3 elements, angular magnification 0.714

- lens: US4929068A/numerical-example-4
- source: US4929068A
- example: Numerical Example 4 in text.md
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
with spherical surfaces only. The angular magnification is 0.714.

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
| 1 | 0.8859 | 0.03 | 1.60311 / 60.7 | element 1 |
| 2 | 0.4501 | 0.1356 | air |  |
| 3 | -1.476 | 0.49 | 1.49171 / 57.4 | element 2 |
| 4 | -2.066 | 0.0015 | air |  |
| 5 | 0.8439 | 0.03 | 1.51633 / 64.1 | element 3 |
| 6 | 3.7497 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.714 |  | 0.006 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the sizes in a unit of its own, about 1 for the front lens radius; the numbers
  are entered as mm. A real converter is several ten times larger.
- This is an attachment in front of another lens: parallel light comes in and leaves parallel. The
  angular magnification is the one printed as "Afocal Magnification".
- D 2 is printed as 1.1356. With 0.1356 the printed ratio D/L = 0.713 and the printed magnification
  0.714 come out (0.475 with 1.1356). 0.1356 is used.
- With the printed numbers the light leaves parallel for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
