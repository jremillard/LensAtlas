# Quartz objective for optical recording at 266 nm, NA 0.4, f 4.5 mm

- lens: US5822287A/fig-8
- source: US5822287A
- example: Table 1 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 0.4
- wavelength_um: 0.266
- reading: AI

## Description

A single quartz lens with two aspheric faces by Sony, for writing discs with ultraviolet light of
266 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 266 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.6.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.50144 | 2.5 | 1.499679 | objective, synthetic quartz, asphere |
| 2 | -14.83532 | 3.001502 | air | asphere |
| 3 | infinity | 2.5e-06 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.177604 | -2.08109E-03 | -2.44232E-04 |
| 2 | -175.12805 | 1.66201E-03 | 1.03811E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.018 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as "45 mm"; the decimal point is lost. The table gives 4.500 mm, and
  the text prints 4.8675 mm for 532 nm.
- Misprint corrected: on surface 2 A is +0.166201E-02 and B is +0.103811E-02. The patent text has
  -0.166201E-02 and -0.103811E+00. This is the only change of signs and powers of ten that makes the
  lens sharp: 0.008 waves on the axis (the patent prints 0.006); as printed it is hundreds of waves.
- In the patent a Fresnel zone plate (not given in numbers) corrects the lens for 532 nm.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.008 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
