# Folded eyepiece with relay lens for a head-mounted display, field 110 degrees, example 2

- lens: US6366400B1/example-2
- source: US6366400B1
- example: Numerical example 2, in text.md
- type: headset eyepiece
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -10.493
- half_field_deg: 55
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
- Half field: 55 degrees.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 16 | air | stop |
| 2 | sphere | -159.812 | 2.5 | 1.5160/64.20 |  |
| 3 | sphere | -310.915 | 17.5 | air | half mirror, passed here |
| 4 | even asphere | -39.233 | -17.5 | mirror | half mirror, reflects here |
| 5 | sphere | -310.915 | 17.5 | mirror | half mirror, reflects here |
| 6 | even asphere | -39.233 | 9 | 1.4914/59.93 | half mirror, passed here |
| 7 | sphere | -40.898 | 0.1 | air |  |
| 8 | sphere | 65.853 | 35.685 | 1.8484/30.33 |  |
| 9 | sphere | -29.992 | 1.358 | air |  |
| 10 | sphere | -17.145 | 1.2 | 1.7985/22.60 |  |
| 11 | sphere | 69.284 | 0.206 | air |  |
| 12 | sphere | 91.614 | 3.904 | 1.7545/51.57 |  |
| 13 | sphere | -30.686 | 0.1 | air |  |
| 14 | sphere | 133.926 | 3.062 | 1.7545/51.57 |  |
| 15 | sphere | -57.212 | 0.1 | air |  |
| 16 | sphere | 44.381 | 16.78 | 1.4875/70.44 |  |
| 17 | sphere | -56.598 | 0.1 | air |  |
| 18 | sphere | 24.701 | 12.705 | 1.7125/53.10 |  |
| 19 | sphere | 49.723 | 0.1 | air |  |
| 20 | sphere | 25.458 | 5.6 | 1.7570/51.14 |  |
| 21 | sphere | 35.671 | 5 | air |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 5.05814E-07 | -1.08683E-09 | 1.74454E-12 | -1.0265E-15 |
| 6 | 0 | 5.05814E-07 | -1.08683E-09 | 1.74454E-12 | -1.0265E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -10.493 | mm | 0.042 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. Surface 1 is the pupil of the eye.
- ε of the patent is K + 1.
- The patent also prints the focal length of the eyepiece part (surfaces 2 to 7, 21.625 mm) and of
  the relay part (the rest, 20.19 mm). The table gives 21.62 and 20.21 mm.
- The focal length of the whole system is negative, because the relay lens turns the picture round.
- The table was read by an AI from the text of the patent and traced before it was taken.
