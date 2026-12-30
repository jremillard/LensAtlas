# Single aspheric lens for video discs, 4.3 mm, NA 0.5

- lens: US4449792A/embodiment-2
- source: US4449792A
- example: Embodiment 2, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- numerical_aperture: 0.5
- wavelength_um: 0.78
- reading: AI

## Description

A lens of one element, aspheric on both sides, for reading video discs with laser light, by Olympus.
It takes the place of objectives with three or four lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, a common laser diode. The patent names no wavelength.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.3.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.192124 | 3.8795 | 1.486012 | asphere |
| 2 | -3.646483 | 1.79649 | air | asphere |
| 3 | infinity | 1.2 | 1.51072 | cover layer of the disc |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.13264 | 4.0055E-04 | 1.104E-05 | -8.2616E-05 | 1.576E-06 |
| 2 | -7.29327 | -6.1172E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.0172 | printed | Embodiment 2, in text.md |
| bf | paraxial image behind the last surface |  | 1.2 | mm | 0.01 | printed | Embodiment 2, in text.md: l |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives a numerical aperture of 0.4 to 0.5. 0.5 is used here.
- Ray trace: the light on the axis comes together with a path difference of 0.12 wavelengths up to a
  numerical aperture of 0.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
