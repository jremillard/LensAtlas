# Coupling lens and objective for optical discs, NA 0.85, 405 nm

- lens: US6512640B2/example-30
- source: US6512640B2
- example: Example 30 in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.9074
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

The optics of an optical disc player by Konica: a coupling lens (one plastic lens with diffractive
rings) and an objective with a very large aperture for a cover layer of 0.1 mm. The coupling lens
corrects the color error of the objective. It moves along the axis to correct errors of the cover
thickness, the wavelength and the temperature; the table has the standard position.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at 405 nm, first order. A
  negative C2 focuses.

## System

- Object at a distance of 6 from surface 1.
- Stop: surface 3, diameter 3.
- Aperture: 3 mm diameter at the stop.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -226.959 | 1.2 | 1.52491 / 56.5 | coupling lens, diffractive, asphere |
| 2 | -6.733 | 5 | air | diffractive, asphere |
| 3 | 1.194 | 2.65 | 1.52491 / 56.5 | objective, asphere |
| 4 | -0.975 | 0.355 | air | asphere |
| 5 | infinity | 0.1 | 1.6195 / 30 | cover layer of the disc |
| 6 | infinity | -0.0002704 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.0245E-02 | 9.665E-04 | -5.9104E-04 | 8.9735E-05 | 0 | 0 | 0 | 0 | 0 |
| 2 | -4.3181 | 1.5848E-03 | 8.6137E-04 | -2.0117E-04 | 1.3168E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.683354 | 1.62029E-02 | 1.54908E-03 | 2.89288E-03 | -3.67711E-04 | -3.58222E-04 | 1.48419E-04 | 1.19603E-04 | -3.02302E-05 | -1.1052E-05 |
| 4 | -21.704418 | 3.08021E-01 | -6.39499E-01 | 5.85364E-01 | -2.15623E-01 | -2.52265E-04 | 0 | 0 | 0 | 0 |

Diffractive terms, in mm of light path at 0.405 µm:

| surface | C2 | C4 |
|---|---|---|
| 1 | -0.022967 | 0.0021037 |
| 2 | -0.017113 | 0.00082815 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.27 | 1 | 0.006 | printed | row 0.1 to 0.5 of the table of examples, two digits |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A8 of surface 3 is +0.00289288 and A6 of surface 4 is -0.639499; the text has
  the opposite signs. The same objective is in examples 28, 29, 31 and 32 with the right signs.
- Positions: light source 6 mm in front of surface 1 and 5 mm between the lenses, the standard
  conditions in the table of wave errors.
- Aperture: the size of the diaphragm is 2 x focal length x numerical aperture of the objective (2 x
  1.765 mm x 0.85 = 3 mm).
- Check: the wave error on the axis is 0.012 waves (rms) at the best focus; the patent prints 0.008.
- The table was read by an AI from the text of the patent and traced before it was taken.
