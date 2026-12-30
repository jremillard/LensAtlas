# Plastic objective with a step against heat for DVD, 2.4 mm, NA 0.65

- lens: US6822800B2/example-6
- source: US6822800B2
- example: Example 6 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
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
- Entrance pupil diameter 3.12.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.512 | 1.44 | 1.54044 | element 1, asphere |
| 2 | -6.076 | 1.2183 | air | asphere |
| 3 | infinity | 0.6 | 1.57961 | cover layer of the disc |
| 4 | infinity | -2.68e-05 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.47 | -8.446E-04 | -3.003E-04 | -4.283E-05 | -1.002E-04 | 2.4673E-05 |
| 2 | 0 | 3.637E-02 | -1.455E-02 | 5.369E-03 | -1.199E-03 | 1.1816E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.0096 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones with a step between them, 1.42 mm from the axis. The table has the central
  zone. The outer zone (up to 1.56 mm) has the radius 1.515, K -0.47, A4 -0.0008348, A6 -0.0002951,
  A8 -4.296e-05, A10 -9.793e-05, A12 2.4085e-05, and is shifted by -0.008549 mm along the axis. This
  makes a path difference of -7 waves: it keeps the focus sharp when the lens gets warm.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.000 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
