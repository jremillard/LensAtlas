# Single aspheric lens for optical discs, 4 mm, magnification -0.35

- lens: US4842388A/embodiment-6
- source: US4842388A
- example: Preferred Embodiment No. 6, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- focal_length_mm: 4
- magnification: -0.35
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

- Object at a distance of 14.2408 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.45. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.1 | 4.6 | 1.785691 | asphere |
| 2 | -6.816 | 2.66214 | air | asphere |
| 3 | infinity | 1.2 | 1.57221 | cover layer of the disc |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.58024 | -3.11733E-03 | -1.68631E-04 | -1.8999E-06 | -1.81188E-06 |
| 2 | 2.13568 | 5.83291E-03 | -5.19808E-04 | 2.84781E-05 | 1.46632E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | Preferred Embodiment No. 6, in text.md |
| bf | paraxial image behind the last surface |  | 1.2 | mm | 0.02 | printed | text.md: thickness of the disc |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A10 of surface 2 is printed 1.46632 without its power of ten. With 1.46632E-6 the lens is sharp to
  0.03 wavelengths, with any other power it is not.
- The distance of the laser is not printed. 14.2408 mm was calculated from the magnification -0.35.
- Aperture: the numerical aperture is not printed. 0.45, the usual one for these discs, is used
  here.
- Ray trace: the light on the axis comes together with a path difference of 0.03 wavelengths up to a
  numerical aperture of 0.45, so the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
