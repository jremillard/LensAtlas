# Single aspheric lens for optical discs, 4 mm, magnification -0.2

- lens: US4842388A/embodiment-2
- source: US4842388A
- example: Preferred Embodiment No. 2, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- focal_length_mm: 4
- magnification: -0.2
- numerical_aperture: 0.45
- wavelength_um: 0.78
- reading: AI

## Description

A lens of one element, aspheric on both sides, that focuses the spreading light of a laser diode on
an optical disc without a collimator, by Tanaka. It is made for a wide field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 23.2784 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.45. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8 | 4 | 1.78569 | asphere |
| 2 | -9.755 | 2.18414 | air | asphere |
| 3 | infinity | 1.2 | 1.57221 | cover layer of the disc |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.062211 | -1.99885E-03 | -1.04115E-04 | -5.53717E-06 | -2.10252E-07 | -1.20303E-08 | 4.68164E-10 | -9.88946E-11 | 6.99966E-12 | -8.75783E-13 |
| 2 | 16.4482 | 6.46581E-03 | -4.46152E-04 | 1.06107E-04 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | Preferred Embodiment No. 2, in text.md |
| bf | paraxial image behind the last surface |  | 1.2 | mm | 0.02 | printed | text.md: thickness of the disc |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: A8 of surface 2 is printed 1.06107E-6. With 1.06107E-4 the path difference falls from
  1.9 to 0.01 wavelengths.
- The distance of the laser is not printed. 23.2784 mm was calculated from the magnification -0.2.
- Aperture: the numerical aperture is not printed. 0.45, the usual one for these discs, is used
  here.
- Ray trace: the light on the axis comes together with a path difference of 0.01 wavelengths up to a
  numerical aperture of 0.45, so the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
