# Disc lens for a thin disc, NA 0.6

- lens: US5162949A/example-1
- source: US5162949A
- example: Example 1
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- numerical_aperture: 0.6
- wavelength_um: 0.78
- reading: AI

## Description

A single lens for optical disc players with a large numerical aperture of 0.6. Both faces are
aspheric. It is made for a thin disc of 0.75 mm, which makes it less sensitive to a tilted disc.
From Sony.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.88.
- Field: image heights up to 0.042.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6477545 | 1.9 | 1.582509 | asphere |
| 2 | -5.3091039 | 0.903175 | air | working distance, asphere |
| 3 | infinity | 0.75 | 1.57 | disc, polycarbonate |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.279372 | -7.5198E-03 | -3.13881E-03 | 4.52206E-04 | -4.34638E-04 |
| 2 | -23.231301 | 7.06198E-03 | -1.86959E-03 | -1.11016E-03 | 6.295059E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.0096 | printed | data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints C = -0.111016E-3 (the term r⁸) for the second surface. The power of ten is
  wrong: with -0.111016E-2 the path difference falls from 0.72 to 0.007 waves, in agreement with the
  printed wave aberration of 0.002 waves (root mean square). No other single number does this.
- The table was read by an AI from the text of the patent and traced before it was taken.
