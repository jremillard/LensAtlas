# Objective lens for blue-laser discs, one element, 2.35 mm, NA 0.851

- lens: US6819504B2/embodiment-2
- source: US6819504B2
- example: Second embodiment in text.md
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
disc. It has two aspheric surfaces. It is made so that an error of the cover layer can be corrected
by moving the collimator.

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
| 1 | 1.753 | 2.4 | 1.7625 | element 1, asphere |
| 2 | 32.977 | 0.896 | air | asphere |
| 3 | infinity | 0.1 | 1.62231 | cover layer of the disc |
| 4 | infinity | 0.000438 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.52 | 3.2109E-03 | 6.118E-04 | 1.42E-04 | -6.556E-08 | 6.403E-06 |
| 2 | 0 | 6.0137E-02 | -2.8099E-02 | 5.516E-03 | 5.49E-05 | -1.31E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.35 | mm | 0.0094 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: K of surface 1 is -0.5200, the patent text has -0.6500, the number of the
  comparative example. With K free, the smallest wave error (0.0003 waves) comes at -0.51999. As
  printed, the rays do not meet (12 waves).
- Check: the wave error on the axis is below 0.001 waves over the printed aperture, so the table is
  right.
- The table was read by an AI from the text of the patent and traced before it was taken.
