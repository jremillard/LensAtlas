# Objective for blue-laser discs, one lens, 1.78 mm, NA 0.85

- lens: US6922289B2/example-15
- source: US6922289B2
- example: Example 15 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.782
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

A single glass lens by Minolta with two aspheric faces and a very large aperture for discs with a
thin cover layer (0.1 mm), light of 405 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.0294.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.18 | 2 | 1.58598 | objective, asphere |
| 2 | -3.395 | 0.604 | air | asphere |
| 3 | infinity | 0.1 | 1.6204 | cover layer of the disc |
| 4 | infinity | 0.0004192 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.72492 | 1.8873E-02 | 2.8324E-03 | 4.67178E-03 | -9.5043E-04 | -1.398E-04 | 5.2346E-04 | -1.31473E-04 |
| 2 | 0 | 2.83223E-01 | -2.6884E-01 | 1.43521E-01 | -3.09805E-02 | -4.89917E-03 | 2.64576E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.782 | mm | 0.00713 | printed | condition (3), r1/f, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length follows from the printed values of the conditions (r1/f and d/f).
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.014 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
