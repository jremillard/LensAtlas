# Plastic objective with a step against heat for CD, 3.4 mm, NA 0.5

- lens: US6822800B2/example-5
- source: US6822800B2
- example: Example 5 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- numerical_aperture: 0.5
- wavelength_um: 0.79
- reading: AI

## Description

A plastic lens by Asahi (Pentax) for a CD player. A small step on the front face shifts the light of
the outer zone by whole waves, which reduces the error when the temperature changes. Light of 790
nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 790 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.4.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.158 | 1.6 | 1.53653 | element 1, asphere |
| 2 | -8.74 | 1.757 | air | asphere |
| 3 | infinity | 1.2 | 1.57307 | cover layer of the disc |
| 4 | infinity | -8.69e-05 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.52 | -3.592E-04 | 1.935E-04 | -1.589E-05 | -4.443E-05 | 1.572E-06 |
| 2 | 0 | 7.7E-03 | 6.74E-04 | -1.453E-03 | 4.19E-04 | -4.295E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.0136 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones with a step between them, 1.51 mm from the axis. The table has the central
  zone. The outer zone (up to 1.7 mm) has the radius 2.159, K -0.52, A4 -0.000358, A6 0.0001929, A8
  -1.55e-05, A10 -4.442e-05, A12 1.6e-06, and is shifted by -0.002945 mm along the axis. This makes
  a path difference of -2 waves: it keeps the focus sharp when the lens gets warm.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.000 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
