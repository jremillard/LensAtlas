# Plano-convex gradient-index disc lens, NA 0.45

- lens: US4668055A/example-2
- source: US4668055A
- example: Example 2
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.319
- numerical_aperture: 0.45
- wavelength_um: 0.78
- reading: AI

## Description

A lens for optical disc players made of gradient glass, round on one side and flat on the other. The
index falls with the distance from the axis, which corrects the errors of the one round surface. The
light goes through the disc, which is part of the table. From Nippon Sheet Glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- The patent gives the index as n² = N0² (1 - (g r)² + h4 (g r)⁴ + h6 (g r)⁶ + …). The table here
  has the same curve as a series for n(r) itself.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.8871.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.075 | 1.654 | gradient |  |
| 2 | infinity | 2.6 | air | working distance |
| 3 | infinity | 1.2 | 1.57 | disc |

Materials are gradient glass (the table below) and the index alone.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 | N6 | N7 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.78 | 1.59 | -1.34355E-02 | -2.020833555E-04 | -1.705685697398E-05 | -1.569724799742E-07 | -3.494283425332E-09 | -1.409667643715E-10 | -3.319215485624E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.319 | mm | 0.0173 | printed | data of the embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The wavelength of the indexes is not printed. 0.78 um, the usual laser of disc players, is
  assumed.
- The table was read by an AI from the text of the patent and traced before it was taken.
