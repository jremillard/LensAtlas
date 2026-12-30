# Folded eyepiece with relay lens for a head-mounted display, field 90 degrees, example 4

- lens: US6366400B1/example-4
- source: US6366400B1
- example: Numerical example 4, in text.md
- type: headset eyepiece
- elements: 10
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -12.441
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
| 2 | sphere | 1312.556 | 17.5 | 1.4930/58.34 | half mirror, passed here |
| 3 | even asphere | -55.466 | -17.5 | mirror | half mirror, reflects here |
| 4 | sphere | 1312.556 | 17.5 | mirror | half mirror, reflects here |
| 5 | even asphere | -55.466 | 2.5 | air | half mirror, passed here |
| 6 | even asphere | -50.363 | 23.171 | 1.7985/22.60 |  |
| 7 | sphere | -46.639 | 1.905 | air |  |
| 8 | sphere | -18.492 | 1 | 1.6774/27.91 |  |
| 9 | sphere | 47.231 | 1.656 | air |  |
| 10 | sphere | -106.781 | 19.968 | 1.8500/40.04 |  |
| 11 | sphere | -30.1 | 0.1 | air |  |
| 12 | sphere | 37.898 | 28 | 1.7545/51.57 |  |
| 13 | sphere | -39.152 | 3.416 | air |  |
| 14 | sphere | -27.349 | 1 | 1.7985/22.60 |  |
| 15 | sphere | -48.314 | 10.43 | air |  |
| 16 | sphere | 23.648 | 7.112 | 1.6174/57.85 |  |
| 17 | sphere | -27.552 | 0.1 | air |  |
| 18 | sphere | -26.817 | 26.142 | 1.8266/23.31 |  |
| 19 | sphere | -43.707 | 6 | air |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.21787E-06 | 5.9342E-10 | -1.07595E-12 | 1.00643E-15 |
| 5 | 0 | 1.21787E-06 | 5.9342E-10 | -1.07595E-12 | 1.00643E-15 |
| 6 | 0 | -1.17105E-05 | 1.07602E-07 | -3.51782E-10 | 7.34469E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -12.441 | mm | 0.0498 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. Surface 1 is the pupil of the eye.
- ε of the patent is K + 1.
- The patent also prints the focal length of the eyepiece part (surfaces 2 to 5, 19.094 mm) and of
  the relay part (the rest, 17.923 mm). The table gives 19.11 and 17.96 mm.
- The focal length of the whole system is negative, because the relay lens turns the picture round.
- The table was read by an AI from the text of the patent and traced before it was taken.
