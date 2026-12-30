# Optical disc lens, one aspheric element, focal length 4 mm, NA 0.5, disc cover 1.2 mm

- lens: US4927247A/example-3
- source: US4927247A
- example: Example 3
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 1.0
- wavelength_um: 0.8
- reading: AI

## Description

A lens for writing and reading optical discs with a laser near 800 nm. It is one element with two
aspheric faces. The lens and the cover of the disc are made of materials with low dispersion, so the
focus hardly moves when the laser jumps to another wavelength. By Matsushita.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 800 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.5.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.25 | 2 | 1.43084 | asphere |
| 2 | -5.392 | 2.1658 | air | asphere |
| 3 | infinity | 1.2 | 1.57153 | cover of the disc |
| 4 | infinity | 0 | air |  |

Materials are the index at 800 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3422186 | -2.75522E-03 | -5.986182E-04 | 1.178607E-04 | -6.066795E-05 |
| 2 | -5.20678 | 6.712725E-03 | -1.140618E-03 | -2.540221E-04 | 3.876677E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.005 | printed | Example 3 |
| focus | distance from the last surface to the image | object at infinity | 0 | mm | 0.002 | printed | Example 3: the spot lies on the rear face of the cover |

## Printed but not compared

- Shift of the focus with the wavelength: see the notes.

## Notes

- A8 of surface 2 is printed "-2540221e-3", without the point. It is read as -.2540221e-3, like all
  the other numbers.
- Correction. A8 of surface 1: printed 1.178607e-05, used here 1.178607e-04. With the printed number
  the outer rays miss the focus by 0.34 mm along the axis, with the corrected one all rays meet
  within 0.0007 mm. All signs, powers of ten and single digits of the aspheric terms were tried; no
  other single change comes close.
- The patent also prints the local dispersion 1/((n(795 nm) - n(805 nm)) / (n - 1)): 3900 for the
  lens and 1780 for the cover. With them the focus moves by 0.000742 mm between 795 and 805 nm. The
  patent prints 0.000734 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
