# Objective for blue-laser discs, one lens, 1.17 mm, NA 0.804

- lens: US6922289B2/example-9
- source: US6922289B2
- example: Example 9 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.166
- numerical_aperture: 0.804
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
- Entrance pupil diameter 1.87493.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.061 | 1.6 | 1.79976 | objective, asphere |
| 2 | -2.548 | 0.323 | air | asphere |
| 3 | infinity | 0.1 | 1.6204 | cover layer of the disc |
| 4 | infinity | 7.13e-05 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.69253 | 2.21394E-02 | -8.51351E-04 | -8.93629E-04 | -2.80796E-03 | -4.16396E-02 | 3.3871E-02 | -2.77796E-02 |
| 2 | 0 | 8.27968E-01 | -4.68761E+00 | 1.08381E+01 | -5.67677E-01 | -4.90836E+01 | 8.67003E+01 | -4.27494E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.166 | mm | 0.00466 | printed | condition (3), r1/f, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length follows from the printed values of the conditions (r1/f and d/f).
- The patent text prints NA 0.85 for this example. But its table of the shape (condition 9) ends at
  a height of 0.9375 mm on surface 1, which is NA 0.80, and the lens is sharp only up to there: at
  0.85 the wave error would be 10 waves, at 0.804 it is below 0.02. So the aperture here is 0.804.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.008 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
