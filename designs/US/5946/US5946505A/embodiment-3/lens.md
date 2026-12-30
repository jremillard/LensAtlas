# Camera eyepiece, 2 elements, 71.43 mm

- lens: US5946505A/embodiment-3
- source: US5946505A
- example: Embodiment 3 in text.md
- type: camera eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.43
- half_field_deg: 8.005
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a single-lens reflex camera by Samsung from the patent "Finder system for a single
lens reflex camera". A window, a negative and a positive plastic lens show the focusing screen, seen
over a roof mirror, at a focal length of 71.43 mm. The surfaces are listed from the eye to the
screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. Use a pupil of 4 mm for drawings.
- Half field: 8.005 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.516 / 64.2 | plate |
| 2 | infinity | 3.5 | air |  |
| 3 | -17.599 | 2 | 1.59 / 30.9 | element 1 |
| 4 | -75.924 | 0.5 | air |  |
| 5 | infinity | 5.6 | 1.492 / 57.5 | element 2 |
| 6 | -14.355 | 82.16754 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 1.5922 | 1.37E-05 | -8.015E-07 | 1.525E-08 | -1.919E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.43 | mm | 0.286 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the negative lens is printed as 1.585 and taken as 1.59. As printed the focal length
  is 70.55 mm; with it the printed 71.43 mm follows, and so do the five focal lengths with a
  correcting lens (78.18, 74.78, 67.99, 64.59 and 61.19 mm).
- Light is traced backwards here, from the eye to the focusing screen. The stop is the pupil of the
  eye in front of surface 1; its distance is not given.
- The patent also adds a correcting lens in front (1.3 mm thick, index 1.492 / 57.5, first face
  flat, 5.6 mm before surface 1). Its second radius is 522.24 mm for -2 diopters; the other ones are
  271.163, -462.379, -221.082 and -139.943 mm.
- The table prints 3.000 behind the last surface; that is not the distance of the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
