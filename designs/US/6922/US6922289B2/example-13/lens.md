# Objective for blue-laser discs, one lens, 1.18 mm, NA 0.85

- lens: US6922289B2/example-13
- source: US6922289B2
- example: Example 13 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.177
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
- Entrance pupil diameter 2.0009.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.976 | 1.63 | 1.79976 | objective, asphere |
| 2 | -6.893 | 0.242 | air | asphere |
| 3 | infinity | 0.1 | 1.6204 | cover layer of the disc |
| 4 | infinity | -0.0001085 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.6359 | 3.57973E-02 | 8.99961E-03 | 3.05719E-02 | -2.38903E-02 | -1.13138E-02 | 4.55393E-02 | -3.11779E-02 |
| 2 | 0 | 1.48756E+00 | -8.61159E+00 | 1.96144E+01 | 0 | -4.04821E+00 | -4.05779E+02 | 9.06423E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.177 | mm | 0.00471 | printed | condition (3), r1/f, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length follows from the printed values of the conditions (r1/f and d/f).
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.006 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
