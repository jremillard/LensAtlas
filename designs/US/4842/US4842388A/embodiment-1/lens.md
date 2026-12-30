# Single aspheric lens for optical discs, 4 mm, magnification -0.2

- lens: US4842388A/embodiment-1
- source: US4842388A
- example: Preferred Embodiment No. 1, in text.md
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

- Object at a distance of 22.7959 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.45. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2 | 4.2 | 1.61469 | asphere |
| 2 | -5.3111 | 2.038136 | air | asphere |
| 3 | infinity | 1.2 | 1.57221 | cover layer of the disc |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.150002 | -3.68053E-03 | -3.01191E-04 | 1.73907E-06 | -5.05962E-06 |
| 2 | -11.4616 | 1.14305E-03 | -2.08737E-04 | 9.19832E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | Preferred Embodiment No. 1, in text.md |
| bf | paraxial image behind the last surface |  | 1.2 | mm | 0.02 | printed | text.md: thickness of the disc |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiment 5 of the patent is left out: its image lies 0.3 mm away from the printed place and it
  is not sharp, so more than one number must be wrong.
- The distance of the laser is not printed. 22.7959 mm was calculated from the magnification -0.2.
- Aperture: the numerical aperture is not printed. 0.45, the usual one for these discs, is used
  here.
- Ray trace: the light on the axis comes together with a path difference of 0.01 wavelengths up to a
  numerical aperture of 0.45, so the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
