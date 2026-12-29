# Catadioptric telephoto lens of 700 mm, F/8, by Questar

- lens: US4061420A/example-2
- source: US4061420A
- example: Example II, FIG. 1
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
| 1 | sphere | -144.4 | 13.5 | 1.5168/64.2 | corrector plate |
| 2 | even asphere | -233.85 | 139.3 | air | back of the corrector plate |
| 3 | sphere | -663.7 | 11.05 | 1.5168/64.2 | Mangin mirror, front |
| 4 | sphere | -432.5 | -11.05 | mirror | primary mirror, back of the Mangin mirror |
| 5 | sphere | -663.7 | -139.3 | air | Mangin mirror, front |
| 6 | even asphere | -233.85 | 108.52 | mirror | secondary mirror, middle of the back of the corrector plate |
| 7 | sphere | 56.59 | 4.5 | 1.5234/51.5 |  |
| 8 | sphere | 128.78 | 13.53 | air |  |
| 9 | sphere | -182.55 | 6.7 | 1.5234/51.5 |  |
| 10 | sphere | 73.45 | 110 | air |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -8.144077030667E-09 | -2.502363884035E-13 |
| 6 | 0 | -8.144077030667E-09 | -2.502363884035E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 700 | mm | 5 | printed | table header |
| bf | back focal length |  | 110 | mm | 1.5 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints R_3 = -633.7 for the front of the Mangin mirror. With it the focal
  length is 935 mm instead of 700 mm. With -663.7, one digit changed, focal length and image
  distance fit, and R_3 / R_4 lies within the limits that the patent gives (1.48 to 1.68). So -663.7
  is used in rows 3 and 5.
- Tolerances: the mirror radii are printed with three or four digits, and the secondary mirror
  magnifies such rounding, so the focal length and image distance have wider tolerances than usual.
- Asphere: the patent does not print coefficients. It prints how much glass is removed from the back
  of the corrector plate, in wavelengths of 587.6 nm, at ten distances from the axis. The two terms
  here are a fit through these numbers. Its largest error is 0.58 wavelengths.
- Field: half the diagonal of the 24 x 36 mm picture named in the text.
- The mirror in the middle of the corrector plate is on the same aspheric surface, so rows 2 and 6
  have the same terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
