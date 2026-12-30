# Optical disc lens, one aspheric element, focal length 3.5 mm, NA 0.5, disc cover 2 mm

- lens: US4927247A/example-1
- source: US4927247A
- example: Example 1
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
| 1 | 2.05 | 1.8 | 1.43084 | asphere |
| 2 | -4.195 | 1.2504 | air | asphere |
| 3 | infinity | 2 | 1.51032 | cover of the disc |
| 4 | infinity | 0 | air |  |

Materials are the index at 800 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.5453524 | -7.050449E-04 | -3.878262E-04 | 1.043915E-04 | -1.152889E-04 |
| 2 | -6.086752 | 7.675075E-03 | -2.239316E-03 | -3.860439E-04 | 8.900087E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.005 | printed | Example 1 |
| focus | distance from the last surface to the image | object at infinity | 0 | mm | 0.002 | printed | Example 1: the spot lies on the rear face of the cover |

## Printed but not compared

- Shift of the focus with the wavelength: see the notes.

## Notes

- Correction. A8 of surface 2: printed 3.860439e-04, used here -3.860439e-04. With the printed
  number the outer rays miss the focus by 0.65 mm along the axis, with the corrected one all rays
  meet within 0.0005 mm. All signs, powers of ten and single digits of the aspheric terms were
  tried; no other single change comes close.
- The patent also prints the local dispersion 1/((n(795 nm) - n(805 nm)) / (n - 1)): 3900 for the
  lens and 2580 for the cover. With them the focus moves by 0.000609 mm between 795 and 805 nm. The
  patent prints 0.000601 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
