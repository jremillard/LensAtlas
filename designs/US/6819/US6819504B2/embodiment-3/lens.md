# Objective lens for blue-laser discs, one element, 0.587 mm, NA 0.851

- lens: US6819504B2/embodiment-3
- source: US6819504B2
- example: Third embodiment in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.587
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
- Entrance pupil diameter 0.99907.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.428 | 0.629 | 1.67033 | element 1, asphere |
| 2 | -1.992 | 0.179 | air | asphere |
| 3 | infinity | 0.1 | 1.62231 | cover layer of the disc |
| 4 | infinity | 6.34e-05 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.52 | 1.60491E-01 | 5.37045E-01 | 3.17453E+00 | -3.72889E+00 | 4.19709E+01 |
| 2 | 0 | 5.67812E+00 | -3.92966E+01 | 1.38769E+02 | -1.69072E+02 | -1.45119E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.587 | mm | 0.00235 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: the wave error on the axis is below 0.001 waves over the printed aperture, so the table is
  right.
- The table was read by an AI from the text of the patent and traced before it was taken.
