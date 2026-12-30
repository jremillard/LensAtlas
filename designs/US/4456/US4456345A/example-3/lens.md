# Telephoto wide-angle lens, 5 elements, 100 mm

- lens: US4456345A/example-3
- source: US4456345A
- example: EXAMPLE 3 in text.md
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
| 1 | 32.46 | 9.61 | 1.7725 / 49.6 | element 1 |
| 2 | 83.094 | 3.683 | air |  |
| 3 | -135.174 | 3.158 | 1.80518 / 25.4 | element 2 |
| 4 | 63.854 | 6.723 | air |  |
| 5 | 45.879 | 9.824 | 1.56732 / 42.8 | element 3 |
| 6 | -28.817 | 2.632 | 1.7352 / 41.1 | element 4 |
| 7 | -53.831 | 19.416 | air |  |
| 8 | -18.348 | 5.263 | 1.49171 / 57.4 | element 5, asphere |
| 9 | -40.757 | 38.037 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 3.3024E-06 | 7.2842E-09 | 7.9985E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 3 in text.md |
| bf | paraxial focus from the last surface |  | 38.037 | mm | 0.6 | printed | EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the asphere is an image in the text. The printed B, C and D are taken as the terms
  of the powers 4, 6 and 8 divided by 100, the focal length. The text prints how far the asphere
  departs from the sphere at 0.7 and 0.5 times the radius: 1.82 and 0.32 thousandths of the focal
  length; with this reading it comes out so in all three examples (1.82 and 0.32).
- The diaphragm stands between the third and the last lens, behind surface 7. Its exact place is not
  given.
- The table was read by an AI from the text of the patent and traced before it was taken.
