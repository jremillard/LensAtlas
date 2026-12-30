# Plastic objective with a step against heat for DVD, 3.3 mm, NA 0.65

- lens: US6822800B2/example-1
- source: US6822800B2
- example: Example 1 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- numerical_aperture: 0.65
- wavelength_um: 0.66
- reading: AI

## Description

A plastic lens by Asahi (Pentax) for a DVD player. A small step on the front face shifts the light
of the outer zone by whole waves, which reduces the error when the temperature changes. Light of 660
nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 660 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.29.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.06 | 2 | 1.54044 | element 1, asphere |
| 2 | -8.78 | 1.797 | air | asphere |
| 3 | infinity | 0.6 | 1.57961 | cover layer of the disc |
| 4 | infinity | -0.0002037 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -2.987E-04 | 4.66E-05 | -1.052E-05 | 7.045E-06 | -1.367E-06 |
| 2 | 0 | 1.236E-02 | -1.482E-03 | 8.336E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.0132 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones with a step between them, 1.96 mm from the axis. The table has the central
  zone. The outer zone (up to 2.15 mm) has the radius 2.0664, K -0.5, A4 -0.0002921, A6 4.689e-05,
  A8 -1.07e-05, A10 6.956e-06, A12 -1.3276e-06, and is shifted by -0.01832 mm along the axis. This
  makes a path difference of -15 waves: it keeps the focus sharp when the lens gets warm.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.000 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
