# Objective for blue-laser discs, one lens, 1.18 mm, NA 0.85

- lens: US6922289B2/example-12
- source: US6922289B2
- example: Example 12 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.179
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
- Entrance pupil diameter 2.0043.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.944 | 1.64 | 1.79976 | objective, asphere |
| 2 | -228.376 | 0.207 | air | asphere |
| 3 | infinity | 0.1 | 1.6204 | cover layer of the disc |
| 4 | infinity | 0.0001549 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5936 | 3.63797E-02 | 2.01141E-02 | 1.44857E-02 | 6.72918E-03 | 2.91917E-04 | 3.50505E-03 | 1.31256E-03 |
| 2 | 0 | 2.13333E+00 | -1.14751E+01 | 2.79601E+01 | -5.31979E+00 | -7.09525E+01 | 1.09108E-01 | -5.90937E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.179 | mm | 0.00472 | printed | condition (3), r1/f, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length follows from the printed values of the conditions (r1/f and d/f).
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.005 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
