# Objective for DVD and CD, DVD, 3.05 mm, NA 0.6

- lens: US6542314B2/embodiment-1-dvd
- source: US6542314B2
- example: Embodiment 1 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.05
- numerical_aperture: 0.6
- wavelength_um: 0.65
- reading: AI

## Description

A plastic lens by Fuji Photo Optical that reads DVD and CD. Here with the DVD: cover layer 0.6 mm,
light of 650 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 650 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.66.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.90071 | 2.15 | 1.5227 | objective, asphere |
| 2 | -6.04803 | 1.486 | air | asphere |
| 3 | infinity | 0.6 | 1.58 | cover layer of the disc |
| 4 | infinity | -4.51e-05 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 8.823128701E-03 | 5.137300397E-04 | 9.149331834E-05 | -2.180800256E-05 |
| 2 | -1 | 2.404107962E-02 | -6.667989083E-03 | 1.030167064E-03 | -6.529123501E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.0122 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the patent has K = 0 for a parabola. In the usual form this is K = -1, and the wave
  error proves it.
- Outside 3.30 mm (diameter) the front face lies 0.0043718 mm further along the axis. With the DVD
  this is a path of whole waves and does nothing; with the CD it cancels light from the edge.
- The patent prints the last aspheric term of surface 1 as -2.1808E-05 for the inner part and
  without the minus sign for the outer part. The minus sign is right: the wave error is 0.001 waves.
- Embodiment 2 has the same numbers.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
