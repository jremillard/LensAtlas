# Curved mirror for a laser printer, radius 493.642 mm

- lens: US5684618A/example-5
- source: US5684618A
- example: Concrete Example 5, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, mirror
- materials: refractive index
- configurations: 1
- object: finite
- half_field_deg: 35
- wavelength_um: 0.78
- reading: AI

## Description

A single curved mirror by Ricoh that does the work of an f-theta lens in a laser printer. It focuses
the turning beam and makes the spot run at an even speed. A mirror has no color error.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -316.0016 from surface 1.
- Stop: 129.784 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -493.642 | -138.58 | mirror |  |
| 2 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -10 | -2.5417E-09 | -1.0703E-13 | -6.08724E-18 | -5.5486E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| shape | distance of the asphere from the sphere at 0.1 f, divided by f |  | 1.16e-05 |  | 2.32e-07 | printed | Concrete Example 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light comes from the turning mirror 129.784 mm in front of this mirror (L0). It converges to a
  point that would lie 316.002 mm behind the mirror (S0). The mirror turns it back.
- The distance of the drum is not printed. The last thickness is the paraxial focus.
- The patent prints a test number for the shape: the distance between the asphere and a sphere at a
  height of a tenth of the focal length, divided by the focal length. For this mirror it is
  1.16e-05, and the numbers here give the same.
- Check of the scan: up to 35 degrees the focus along the scan line stays within 8.7 mm of a flat
  drum.
- The first aspheric term is printed "A8 = -2.5417e-18", and A8 comes a second time with another
  value. The first one is A4, and it must be -2.5417e-9: only that power of ten gives the printed
  test number 1.16e-5 and a nearly flat field.
- The mirror and the drum lie one above the other. The small tilt that separates the beams is not
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
