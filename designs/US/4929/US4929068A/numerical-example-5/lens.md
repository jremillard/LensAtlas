# Afocal attachment, 3 elements, angular magnification 0.714

- lens: US4929068A/numerical-example-5
- source: US4929068A
- example: Numerical Example 5 in text.md
- type: afocal attachment
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An afocal attachment by Canon Kabushiki Kaisha from the patent "Conversion lens". It has 3 elements,
2 of the surfaces are aspheric. The angular magnification is 0.714.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.2465 | 0.03 | 1.60311 / 60.7 | element 1 |
| 2 | 0.4452 | 0.07 | air |  |
| 3 | 1.19 | 0.4029 | 1.5835 / 29.85 | element 2, asphere |
| 4 | 1.84 | 0.01 | air | asphere |
| 5 | 0.9227 | 0.045 | 1.51633 / 64.1 | element 3 |
| 6 | -1.094 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 3 | 0 | 9.96089E-04 | 7.30163E-05 |
| 4 | 0 | -8.3754E-05 | 6.49051E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.714 |  | 0.006 | printed | Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the sizes in a unit of its own, about 1 for the front lens radius; the numbers
  are entered as mm. A real converter is several ten times larger.
- This is an attachment in front of another lens: parallel light comes in and leaves parallel. The
  angular magnification is the one printed as "Afocal Magnification".
- B and C of the aspheres are taken as the terms of 4th and 6th order; the text has the formula only
  as a picture.
- With the printed numbers the light leaves parallel for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
