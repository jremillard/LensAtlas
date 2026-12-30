# Objective lens for blue-laser discs, one element, 1 mm, NA 0.85

- lens: US6819504B2/embodiment-5
- source: US6819504B2
- example: Fifth embodiment in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.85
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
- Entrance pupil diameter 1.7.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.743 | 1.364 | 1.67033 | element 1, asphere |
| 2 | -1.804 | 0.202 | air | asphere |
| 3 | infinity | 0.1 | 1.62231 | cover layer of the disc |
| 4 | infinity | -0.0003811 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.52 | 3.5838E-02 | 3.81025E-02 | 4.85835E-02 | 3.36867E-03 | 5.29857E-02 |
| 2 | 0 | 4.795E+00 | -3.65747E+01 | 1.74201E+02 | -4.74031E+02 | 5.63992E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: the wave error on the axis is below 0.001 waves over the printed aperture, so the table is
  right.
- The table was read by an AI from the text of the patent and traced before it was taken.
