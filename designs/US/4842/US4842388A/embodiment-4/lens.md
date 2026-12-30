# Single aspheric lens for optical discs, 4 mm, magnification -0.125

- lens: US4842388A/embodiment-4
- source: US4842388A
- example: Preferred Embodiment No. 4, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- focal_length_mm: 4
- magnification: -0.125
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

- Object at a distance of 35.195 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.45. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4 | 3.8 | 1.684429 | asphere |
| 2 | -7.6721 | 1.929225 | air | asphere |
| 3 | infinity | 1.2 | 1.57221 | cover layer of the disc |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.90252 | -5.27421E-03 | -5.17669E-04 | -8.11181E-05 | 2.32456E-05 | -2.15725E-05 | 8.9289E-06 | -2.35518E-06 | 3.36978E-07 | -2.16639E-08 |
| 2 | 15.8112 | 1.03076E-02 | -5.50378E-04 | 1.5723E-04 | 8.29788E-05 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | Preferred Embodiment No. 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the laser is not printed. 35.195 mm was calculated from the magnification -0.125.
- Aperture: the numerical aperture is not printed. 0.45, the usual one for these discs, is used
  here.
- Ray trace: the light on the axis comes together with a path difference of 0.02 wavelengths up to a
  numerical aperture of 0.45, so the whole table is right.
- The drum stands 0.0 mm behind the paraxial focus along the scan line. That evens out the field
  curvature over the scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
