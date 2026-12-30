# Coupling lens and objective for optical discs, NA 0.85, 405 nm

- lens: US6512640B2/example-31
- source: US6512640B2
- example: Example 31 in text.md
- type: optical disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.1993
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

The optics of an optical disc player by Konica: a coupling lens (two cemented lenses, the last face
aspheric) and an objective with a very large aperture for a cover layer of 0.1 mm. The coupling lens
corrects the color error of the objective. It moves along the axis to correct errors of the cover
thickness, the wavelength and the temperature; the table has the standard position.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 7.23 from surface 1.
- Stop: surface 4, diameter 3.
- Aperture: 3 mm diameter at the stop.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.531 | 1 | 1.91409 / 23.8 | coupling lens |
| 2 | 2.551 | 2.1 | 1.71548 / 53.2 | coupling lens |
| 3 | -5.765 | 5 | air | asphere |
| 4 | 1.194 | 2.65 | 1.52491 / 56.5 | objective, asphere |
| 5 | -0.975 | 0.355 | air | asphere |
| 6 | infinity | 0.1 | 1.6195 / 30 | cover layer of the disc |
| 7 | infinity | -0.0008185 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.699858 | -5.3797E-04 | -3.52488E-04 | 5.9579E-05 | -1.52115E-05 | 0 | 0 | 0 | 0 | 0 |
| 4 | -0.683354 | 1.62029E-02 | 1.54908E-03 | 2.89288E-03 | -3.67711E-04 | -3.58222E-04 | 1.48419E-04 | 1.19603E-04 | -3.02302E-05 | -1.1052E-05 |
| 5 | -21.704418 | 3.08021E-01 | -6.39499E-01 | 5.85364E-01 | -2.15623E-01 | -2.52265E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.2 | 1 | 0.006 | printed | row 0.1 to 0.5 of the table of examples, two digits |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions: light source 7.23 mm in front of surface 1 and 5 mm between the lenses, the standard
  conditions in the table of wave errors.
- Aperture: the size of the diaphragm is 2 x focal length x numerical aperture of the objective (2 x
  1.765 mm x 0.85 = 3 mm).
- Check: the wave error on the axis is 0.008 waves (rms) at the best focus; the patent prints 0.008.
- The table was read by an AI from the text of the patent and traced before it was taken.
