# Folded eyepiece with relay lens for a head-mounted display, field 110 degrees, example 1

- lens: US6366400B1/example-1
- source: US6366400B1
- example: Numerical example 1, in text.md
- type: headset eyepiece
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -11.755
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
| 2 | sphere | infinity | 2.5 | 1.5160/64.20 |  |
| 3 | sphere | infinity | 17.5 | air | half mirror, passed here |
| 4 | even asphere | -43.028 | -17.5 | mirror | half mirror, reflects here |
| 5 | sphere | infinity | 17.5 | mirror | half mirror, reflects here |
| 6 | even asphere | -43.028 | 9 | 1.4914/59.93 | half mirror, passed here |
| 7 | sphere | -53.926 | 0.1 | air |  |
| 8 | even asphere | 186.453 | 36 | 1.8487/31.57 |  |
| 9 | sphere | -30.637 | 2.235 | air |  |
| 10 | sphere | -26.44 | 1.2 | 1.7985/22.60 |  |
| 11 | sphere | 50.518 | 0.263 | air |  |
| 12 | sphere | 69.066 | 3.296 | 1.7545/51.57 |  |
| 13 | sphere | -37.064 | 0.1 | air |  |
| 14 | sphere | 59.972 | 2.679 | 1.7545/51.57 |  |
| 15 | sphere | -148.94 | 0.1 | air |  |
| 16 | sphere | 29.13 | 22.161 | 1.4875/70.44 |  |
| 17 | sphere | -524.117 | 0.1 | air |  |
| 18 | sphere | 19.53 | 9.081 | 1.4875/70.44 |  |
| 19 | sphere | 47.511 | 0.1 | air |  |
| 20 | sphere | 18.326 | 3.586 | 1.6657/55.17 |  |
| 21 | sphere | 28.709 | 5 | air |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.5474E-08 | -2.54026E-10 | 1.33218E-13 | -6.07125E-17 |
| 6 | 0 | 2.5474E-08 | -2.54026E-10 | 1.33218E-13 | -6.07125E-17 |
| 8 | 0 | -1.72592E-05 | -2.64225E-08 | 1.61764E-10 | -3.11702E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -11.755 | mm | 0.047 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. Surface 1 is the pupil of the eye.
- ε of the patent is K + 1.
- The patent also prints the focal length of the eyepiece part (surfaces 2 to 7, 22.234 mm) and of
  the relay part (the rest, 20.002 mm). The table gives 22.23 and 20.02 mm.
- The focal length of the whole system is negative, because the relay lens turns the picture round.
- The table was read by an AI from the text of the patent and traced before it was taken.
