# Single plastic lens for optical discs, 4.5 mm, NA 0.46, test version without disc

- lens: US5013143A/fig-3
- source: US5013143A
- example: FIG. 3, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- numerical_aperture: 0.459
- wavelength_um: 0.78
- reading: AI

## Description

An acrylic lens of one element for reading compact discs, by Combined Optical Industries. Both
surfaces are aspheric. This version focuses in air, so that it can be tested easily.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.67.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4 | 3 | 1.4848 | asphere |
| 2 | -3.62377 | 3.39803 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.56094 | 2.02566E-05 | -1.56282E-06 | -7.21319E-08 | -3.66427E-09 |
| 2 | -5.73852 | 2.91488E-03 | -3.37156E-04 | 3.03817E-05 | -1.44043E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image behind the last surface |  | 3.39803 | mm | 0.0136 | printed | table, FOCAL LENGTH BVFL, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term A8 is printed -7.21319e-6. That is a misprint for e-8: with e-8 the light comes together
  within 0.001 wavelengths, with e-6 only within 1.3.
- The patent prints P, which is 1 + K. The back radius is printed without a sign; the lens bulges on
  both sides, so it is negative here, and so are the printed terms B4 to B10.
- The table was read by an AI from the text of the patent and traced before it was taken.
