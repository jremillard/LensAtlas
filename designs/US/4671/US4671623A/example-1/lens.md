# Single aspheric lens for optical discs, 4.35 mm, NA 0.53

- lens: US4671623A/example-1
- source: US4671623A
- example: First numeric example, Table 1, in text.md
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.613.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.734 | 3 | 1.511 | asphere |
| 2 | -7.495 | 1.9 | air | asphere |
| 3 | infinity | 1.25 | 1.49 | cover layer of the disc |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.521 | 2.4E-05 | -1.12E-04 | 2.38E-05 | -3.58E-06 |
| 2 | -15.92 | 3.9E-03 | -8.73E-04 | 1.27E-04 | -1.3E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | First numeric example, Table 1, in text.md |
| bf | paraxial image behind the last surface |  | 1.25 | mm | 0.01 | printed | Table 1, text.md: t |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: A6 of surface 1 is printed 0.112E-3. With -0.112E-3 the path difference falls from 7
  wavelengths to below 0.1.
- The exponents of some terms are lost in the text ("x 10"). They are -5, proven by the ray trace.
- Ray trace: the light on the axis comes together with a path difference of 0.08 wavelengths up to a
  numerical aperture of 0.53, so the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
