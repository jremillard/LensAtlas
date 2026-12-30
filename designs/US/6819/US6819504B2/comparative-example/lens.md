# Objective lens for blue-laser discs, one element, 2.35 mm, NA 0.851

- lens: US6819504B2/comparative-example
- source: US6819504B2
- example: Comparative example in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.35
- numerical_aperture: 0.851
- wavelength_um: 0.405
- reading: AI

## Description

A single lens by Pentax that focuses blue laser light through the 0.1 mm cover layer of an optical
disc. It has two aspheric surfaces. It is the lens of older design with which the patent compares
its own.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.9997.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.741 | 2.38 | 1.7625 | element 1, asphere |
| 2 | 24.984 | 0.913 | air | asphere |
| 3 | infinity | 0.1 | 1.62231 | cover layer of the disc |
| 4 | infinity | -0.0143754 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.65 | 6.211E-03 | 9.619E-04 | 1.716E-04 | 5.128E-06 | 6.18E-06 |
| 2 | 0 | 5.091E-02 | -2.867E-02 | 9.053E-03 | -1.57E-03 | 1.15E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.35 | mm | 0.0094 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of the lens is 1.7625, the patent text has 1.76050, the number of
  the first embodiment. With 1.7625 the focal length is 2.350 mm as printed and the wave error on
  the axis falls from 0.07 to below 0.001 waves; no other single change does that. The light then
  meets 0.014 mm in front of the back of the cover layer.
- Check: the wave error on the axis is below 0.001 waves over the printed aperture, so the table is
  right.
- The table was read by an AI from the text of the patent and traced before it was taken.
