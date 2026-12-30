# Single aspheric lens for optical discs, 4.35 mm, NA 0.53

- lens: US4671623A/example-2
- source: US4671623A
- example: Second numeric example, Table 1, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- numerical_aperture: 0.53
- wavelength_um: 0.78
- reading: AI

## Description

A lens of one element, aspheric on both sides, for reading optical discs, by Chikuma. It is thinner
than usual.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, a common laser diode. The patent names only a laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The K of the patent is 1 + K here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.608.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.98 | 2.5 | 1.616 | asphere |
| 2 | -17.95 | 2.12 | air | asphere |
| 3 | infinity | 1.25 | 1.49 | cover layer of the disc |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.641 | 8.12E-04 | -6.41E-05 | 2.36E-05 | -3.2E-06 |
| 2 | -2.492 | 3.43E-03 | -5.25E-04 | 5.56E-05 | -6.2E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | Second numeric example, Table 1, in text.md |
| bf | paraxial image behind the last surface |  | 1.25 | mm | 0.01 | printed | Table 1, text.md: t |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: A10 of surface 2 is printed without its minus sign (example 1 has it). With the minus
  sign the path difference falls to 0.01 wavelengths, without it no exponent gives a sharp picture.
- The exponents of some terms are lost in the text ("x 10"). They are -5, proven by the ray trace.
- Ray trace: the light on the axis comes together with a path difference of 0.02 wavelengths up to a
  numerical aperture of 0.53, so the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
