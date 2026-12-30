# Laser diode collimator with two aspheric surfaces

- lens: US5020888A/example-1
- source: US5020888A
- example: Example 1
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.0
- numerical_aperture: 0.31
- wavelength_um: 0.83
- reading: AI

## Description

A single glass lens that makes the light of a laser diode parallel. Both faces bulge out and both
are aspheric. The glass has a low index and very little dispersion. The parallel light comes first
here, so the laser is on the right. From Hoya.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.96.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.22265 | 2.65 | 1.497/81.6 | asphere |
| 2 | -13.31522 | 6.589069 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.805713 | -2.19176E-04 | -5.00459E-05 | -7.07755E-06 | -1.0231E-07 |
| 2 | -21.871856 | -9.7864E-04 | -7.52019E-05 | -1.2707E-05 | 1.02635E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.09 | printed | data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index is printed for the d line only (1.497, Abbe number 81.6). The printed focal length of
  8.00 belongs to the laser: with the d line index it is 7.92, with 1.4923 it is 8.00.
- The window of the laser is not in the table. A plate of 0.25 mm gives the sharpest focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
