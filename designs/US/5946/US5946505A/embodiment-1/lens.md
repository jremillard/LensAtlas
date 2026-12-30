# Camera eyepiece, 2 elements, 71.43 mm

- lens: US5946505A/embodiment-1
- source: US5946505A
- example: Embodiment 1 in text.md
- type: camera eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.43
- half_field_deg: 7.635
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
- Half field: 7.635 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.517 / 64.2 | plate |
| 2 | infinity | 3 | air |  |
| 3 | -17.572 | 2 | 1.589 / 30.9 | element 1 |
| 4 | -77.644 | 0.5 | air |  |
| 5 | 2505.55 | 5.57 | 1.492 / 57.5 | element 2 |
| 6 | -14.357 | 82.14 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 1.2966 | 8.427E-06 | -1.061E-06 | 2.121E-08 | -1.142E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.43 | mm | 0.286 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 82.14 | mm | 0.42858 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the negative lens is printed as 1.585 and taken as 1.589. As printed the focal length
  is 70.73 mm; with it the printed 71.43 mm follows and also the printed distance to the screen,
  82.14 mm.
- Light is traced backwards here, from the eye to the focusing screen. The stop is the pupil of the
  eye in front of surface 1; its distance is not given.
- The table was read by an AI from the text of the patent and traced before it was taken.
