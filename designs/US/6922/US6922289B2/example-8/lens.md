# Objective for blue-laser discs, one lens, 1.17 mm, NA 0.85

- lens: US6922289B2/example-8
- source: US6922289B2
- example: Example 8 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.165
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
- Entrance pupil diameter 1.9805.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.043 | 1.6 | 1.79976 | objective, asphere |
| 2 | -2.784 | 0.309 | air | asphere |
| 3 | infinity | 0.1 | 1.6204 | cover layer of the disc |
| 4 | infinity | 0.0001886 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.66845 | 2.47368E-02 | 3.11076E-03 | 5.68184E-03 | -8.89105E-03 | -2.62307E-02 | 3.64878E-02 | -3.65864E-02 |
| 2 | 0 | 1.03753E+00 | -5.5987E+00 | 1.21514E+01 | 0 | -5.54429E+01 | 1.05236E+02 | -6.4789E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.165 | mm | 0.00466 | printed | condition (3), r1/f, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length follows from the printed values of the conditions (r1/f and d/f).
- Misprint corrected: A16 of surface 2 is -6.47890E+01; the patent text has it without the minus
  sign. As printed the wave error is 200 waves, with the minus sign 0.007.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.011 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
