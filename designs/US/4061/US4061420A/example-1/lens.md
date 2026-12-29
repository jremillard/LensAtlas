# Catadioptric telephoto lens of 700 mm, F/8, by Questar

- lens: US4061420A/example-1
- source: US4061420A
- example: Example I, FIG. 1
- type: telephoto, mirrors and lenses
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 700
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A compact mirror lens for a 24 x 36 mm picture, by Questar, from the patent "Catadioptric lens
system". It is less than 0.4 focal lengths long. Light passes an aspheric corrector plate, is
reflected by a Mangin mirror (a lens with a mirror on its back) and then by the middle of the back
of the corrector plate. Two small lenses follow.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -157.5 | 13.5 | 1.5168/64.2 | corrector plate |
| 2 | even asphere | -265.6 | 149.7 | air | back of the corrector plate |
| 3 | sphere | -752 | 11 | 1.5168/64.2 | Mangin mirror, front |
| 4 | sphere | -467 | -11 | mirror | primary mirror, back of the Mangin mirror |
| 5 | sphere | -752 | -149.7 | air | Mangin mirror, front |
| 6 | even asphere | -265.6 | 109.8 | mirror | secondary mirror, middle of the back of the corrector plate |
| 7 | sphere | 64.25 | 4.5 | 1.5234/51.5 |  |
| 8 | sphere | 140.2 | 11.6 | air |  |
| 9 | sphere | -228.3 | 6.7 | 1.5234/51.5 |  |
| 10 | sphere | 85.9 | 120.3 | air |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -5.866746332921E-09 | -2.682568235771E-13 |
| 6 | 0 | -5.866746332921E-09 | -2.682568235771E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 700 | mm | 5 | printed | table header |
| bf | back focal length |  | 120.3 | mm | 1.5 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Tolerances: the mirror radii are printed with three or four digits, and the secondary mirror
  magnifies such rounding, so the focal length and image distance have wider tolerances than usual.
- Asphere: the patent does not print coefficients. It prints how much glass is removed from the back
  of the corrector plate, in wavelengths of 587.6 nm, at ten distances from the axis. The two terms
  here are a fit through these numbers. Its largest error is 0.40 wavelengths.
- Field: half the diagonal of the 24 x 36 mm picture named in the text.
- The mirror in the middle of the corrector plate is on the same aspheric surface, so rows 2 and 6
  have the same terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
