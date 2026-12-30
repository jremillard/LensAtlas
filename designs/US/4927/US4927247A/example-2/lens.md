# Optical disc lens, one aspheric element, focal length 4 mm, NA 0.5, disc cover 2.4 mm

- lens: US4927247A/example-2
- source: US4927247A
- example: Example 2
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
| 1 | 2.38 | 2.2 | 1.48581 | asphere |
| 2 | -7.384 | 1.4752 | air | asphere |
| 3 | infinity | 2.4 | 1.82361 | cover of the disc |
| 4 | infinity | 0 | air |  |

Materials are the index at 800 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.07578067 | -3.032618E-03 | -2.759916E-04 | -3.921291E-05 | 1.444792E-05 |
| 2 | 13.75783 | 1.643672E-02 | -1.105545E-04 | 4.7469E-04 | 8.963654E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.005 | printed | Example 2 |
| focus | distance from the last surface to the image | object at infinity | 0 | mm | 0.002 | printed | Example 2: the spot lies on the rear face of the cover |

## Printed but not compared

- Shift of the focus with the wavelength: see the notes.

## Notes

- Correction. A8 of surface 1: printed 3.921291e-05, used here -3.921291e-05. A10 of surface 1:
  printed -1.444792e-05, used here 1.444792e-05. With the printed numbers the outer rays miss the
  focus by 0.18 mm along the axis, with the corrected ones all rays meet within 0.0013 mm. All
  signs, powers of ten and single digits of the aspheric terms were tried; no other pair of signs
  and powers of ten comes close.
- The patent also prints the local dispersion 1/((n(795 nm) - n(805 nm)) / (n - 1)): 2780 for the
  lens and 1250 for the cover. With them the focus moves by 0.000767 mm between 795 and 805 nm. The
  patent prints 0.000752 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
