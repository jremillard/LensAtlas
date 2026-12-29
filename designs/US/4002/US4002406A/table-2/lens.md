# Abbe condenser with one asphere, NA 0.90

- lens: US4002406A/table-2
- source: US4002406A
- example: Table II, in text.md
- type: microscope condenser
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: AI

## Description

The lens below the stage of a microscope that lights the specimen, by American Optical. It is an
Abbe condenser: a biconvex lens and a plano-convex one. The front surface is aspheric, which removes
most of the spherical aberration and coma of the usual Abbe condenser. The microscope slide is part
of the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 18.9.
- Field: not given.
- Image plane: the back of the microscope slide.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.12 | air | iris |
| 2 | 15.534 | 8.263 | 1.523 / 58.6 | asphere |
| 3 | -69.252 | 0.1 | air |  |
| 4 | 7.679 | 11.149 | 1.523 / 58.6 |  |
| 5 | infinity | 0.4 | air |  |
| 6 | infinity | 1.25 | 1.5244 / 58.3 | microscope slide |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | 2.29394E-07 | -9.06333E-08 | 1.05699E-09 | -1.39724E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5 | mm | 0.042 | printed | claim 2: X = 10.5 mm; the table in units of X |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first surface is the iris, printed as the distance S0 = 6.12 in front of the lens.
- The object is taken far away: the iris stands in the front focal plane, and the light then meets
  on the back of the slide, where the specimen is.
- Expected focal length: the patent prints the table a second time in units of X and says that X is
  10.5 mm for this example. The focal length equals X.
- The equation of the asphere is only a picture in the patent. d, e, f and g are taken as the terms
  with r to the power 4, 6, 8 and 10. The trace confirms it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
