# Folded eyepiece with relay lens for a head-mounted display, field 90 degrees, example 3

- lens: US6366400B1/example-3
- source: US6366400B1
- example: Numerical example 3, in text.md
- type: headset eyepiece
- elements: 10
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -10.778
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a head-mounted display with a very wide field, by Minolta. The light passes one
half-silvered surface, is thrown back by a second one and again by the first, and leaves through the
second. This folding keeps the eyepiece short. A relay lens behind it makes the curved picture that
the eyepiece needs from a small flat display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Half field: 45 degrees.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 17.5 | air | stop |
| 2 | sphere | infinity | 17.5 | 1.4930/58.34 | half mirror, passed here |
| 3 | even asphere | -54.643 | -17.5 | mirror | half mirror, reflects here |
| 4 | sphere | infinity | 17.5 | mirror | half mirror, reflects here |
| 5 | even asphere | -54.643 | 2.5 | air | half mirror, passed here |
| 6 | even asphere | -37.912 | 26.439 | 1.7985/22.60 |  |
| 7 | sphere | -34.068 | 2.987 | air |  |
| 8 | sphere | -19.161 | 1.1 | 1.6668/28.62 |  |
| 9 | sphere | 45.313 | 4.098 | air |  |
| 10 | sphere | 302.586 | 18.62 | 1.8500/40.04 |  |
| 11 | sphere | -30.597 | 0.1 | air |  |
| 12 | sphere | 42.335 | 26.447 | 1.7545/51.57 |  |
| 13 | sphere | -33.823 | 0.934 | air |  |
| 14 | sphere | -30.075 | 1 | 1.7985/22.60 |  |
| 15 | sphere | -204.302 | 16.383 | air |  |
| 16 | sphere | 20.19 | 7.965 | 1.7545/51.57 |  |
| 17 | sphere | -50.025 | 0.129 | air |  |
| 18 | sphere | -46.853 | 23.698 | 1.8469/24.58 |  |
| 19 | sphere | infinity | 0.1 | air |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.0666E-06 | 6.31963E-10 | -1.18029E-12 | 9.63897E-16 |
| 5 | 0 | 1.0666E-06 | 6.31963E-10 | -1.18029E-12 | 9.63897E-16 |
| 6 | 0 | -1.19331E-05 | 6.1335E-08 | -6.024E-11 | 1.34171E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -10.778 | mm | 0.0431 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. Surface 1 is the pupil of the eye.
- ε of the patent is K + 1. For surfaces 3 and 5 the text has "000000". 1 is taken, as in the other
  examples. With it the light meets within 0.004 mm.
- The patent also prints the focal length of the eyepiece part (surfaces 2 to 5, 19.169 mm) and of
  the relay part (the rest, 15.434 mm). The table gives 19.19 and 15.48 mm.
- The focal length of the whole system is negative, because the relay lens turns the picture round.
- The table was read by an AI from the text of the patent and traced before it was taken.
