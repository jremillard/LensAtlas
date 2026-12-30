# Telephoto wide-angle lens, 5 elements, 100 mm

- lens: US4456345A/example-2
- source: US4456345A
- example: EXAMPLE 2 in text.md
- type: telephoto wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto wide-angle lens by Canon Kabushiki Kaisha from the patent "Thin type photographic lens
system". It has 5 elements and 1 aspheric surface. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.935 | 9.983 | 1.7725 / 49.6 | element 1 |
| 2 | 119.814 | 2.497 | air |  |
| 3 | -188.191 | 3.158 | 1.80518 / 25.4 | element 2 |
| 4 | 56.965 | 8.28 | air |  |
| 5 | 60.962 | 8.398 | 1.56732 / 42.8 | element 3 |
| 6 | -33.217 | 2.632 | 1.66755 / 41.9 | element 4 |
| 7 | -66.135 | 20.233 | air |  |
| 8 | -18.806 | 5.263 | 1.49171 / 57.4 | element 5, asphere |
| 9 | -36.015 | 38.077 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.4265E-06 | 7.3818E-09 | 7.4476E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 2 in text.md |
| bf | paraxial focus from the last surface |  | 38.077 | mm | 0.6 | printed | EXAMPLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the asphere is an image in the text. The printed B, C and D are taken as the terms
  of the powers 4, 6 and 8 divided by 100, the focal length. The text prints how far the asphere
  departs from the sphere at 0.7 and 0.5 times the radius: 1.48 and 0.21 thousandths of the focal
  length; with this reading it comes out so in all three examples (1.48 and 0.21).
- The diaphragm stands between the third and the last lens, behind surface 7. Its exact place is not
  given.
- The table was read by an AI from the text of the patent and traced before it was taken.
