# Objective for DVD at 635 nm of high-index glass, NA 0.6

- lens: US6240053B1/objective-206
- source: US6240053B1
- example: Example 1, objective lens 206, in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8511
- numerical_aperture: 0.6
- wavelength_um: 0.635
- reading: AI

## Description

A single lens with two aspheric faces by Ricoh. The glass has an index of 1.73, so the curves stay
flat.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 635 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.4214.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.04808 | 1.5 | 1.726592 | objective, asphere |
| 2 | 124.76465 | 1.5926367178 | air | asphere |
| 3 | infinity | 0.6 | 1.58 | cover layer of the disc |
| 4 | infinity | 0 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.035674 | 8.00204E-03 | 5.45642E-05 | 3.12394E-04 | -2.42959E-04 | 8.68334E-05 | -1.21603E-05 |
| 2 | -10310.38073 | 2.83742E-03 | -1.6478E-03 | 7.24141E-04 | -1.62198E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.005 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance from the lens to the disc is not printed. It was chosen so that the paraxial focus is
  on the back of the cover layer (index of the disc 1.58).
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.003 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
