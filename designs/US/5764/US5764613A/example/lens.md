# Two-lens objective with a solid immersion lens for thin discs, NA 0.8

- lens: US5764613A/example
- source: US5764613A
- example: Tables 1 and 2 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.473
- numerical_aperture: 0.8
- wavelength_um: 0.68
- reading: AI

## Description

An objective by Sony for discs with a cover layer of only 0.1 mm. An aspheric lens is followed by a
plano-convex lens that almost touches the disc. The second lens is thicker than usual, which makes
the pair less sensitive to tilt and decentering.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 680 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.9571.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8194 | 2.6 | 1.494611 | objective, FCD1, asphere |
| 2 | -6.57878 | 1.163402 | air | asphere |
| 3 | 1.25 | 1.4 | 1.513615 | solid immersion lens, BK7 |
| 4 | infinity | 0.075 | air |  |
| 5 | infinity | 0.1 | 1.5769 | cover layer of the disc |
| 6 | infinity | 3.9e-06 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.35476E-03 | -6.55445E-04 | -6.82554E-05 | -1.23316E-05 |
| 2 | 0 | 1.39038E-02 | -5.81075E-03 | 9.70059E-04 | -6.77027E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.473 | mm | 0.00989 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that a second lens of 0.995 mm would be the usual one; the design uses 1.4 mm.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.000 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
