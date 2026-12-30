# Projector lens with one curved mirror for a picture that can be shifted, F/4, throw 0.7 m

- lens: US6771427B1/embodiment-4
- source: US6771427B1
- example: Embodiment 4, tables 13 and 14 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4
- numerical_aperture: 0.1253
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector that stands close to its screen and throws the picture up at a steep angle,
by NEC, from the patent "Imaging optical system". Glass lenses and one aspheric mirror. All parts
share one axis. The lens is sharp over a larger circle than the display needs, so the picture can be
moved sideways by half its width. A display of 0.7 inches fills a screen of 60 inches at 0.7 m.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 61.24 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1253.
- Field: object heights up to 23.
- The middle of the light cone at the object is parallel to the axis.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 51.5 | 14 | 1.62 / 62.2 |  |
| 2 | sphere | 8402.87 | 29.53 | air |  |
| 3 | even asphere | 76.31 | 11 | 1.62 / 62.2 | asphere |
| 4 | sphere | -30.99 | 2 | 1.74 / 31.7 |  |
| 5 | sphere | 237.26 | 61.38 | air |  |
| 6 | sphere | 358.55 | 16.4 | 1.6935 / 53.3 |  |
| 7 | sphere | -68.17 | 5.23 | air |  |
| 8 | sphere | 59.7 | 22 | 1.6131 / 44.4 |  |
| 9 | sphere | 2509.25 | 1.7 | air |  |
| 10 | sphere | -254.23 | 3 | 1.53256 / 45.9 |  |
| 11 | sphere | 38.57 | 16.99 | air |  |
| 12 | even asphere | -26 | 3 | 1.62 / 62.2 | asphere |
| 13 | sphere | -139.86 | 300 | air |  |
| 14 | even asphere | 205.53 | -700 | mirror | asphere |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.351 | -4.5222E-07 | -1.3212E-09 | -8.3071E-13 | -4.8053E-15 | 3.2936E-17 | -8.1805E-20 | 7.4349E-23 |
| 12 | -0.088 | 9.8683E-07 | -1.4119E-09 | 1.9531E-11 | -3.994E-14 | 2.8893E-17 | 3.8128E-20 | -3.7771E-23 |
| 14 | -7.181 | -5.1802E-09 | 9.4568E-14 | -1.1176E-18 | 6.5972E-24 | 3.3104E-31 | -2.0325E-34 | 7.1276E-40 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| screen_scale | image height divided by object height, middle ray, without sign | object height 15 mm | 85.7 |  | 2.6 | printed | text: 0.7 inch display, 60 inch screen |

## Printed but not compared

- The places where the light converges (table 3) and the values of the conditions (table 4).
- Distortion: printed only as an upper limit.

## Notes

- Path of the light: the table starts at the display and ends at the screen. The middle ray of each
  point leaves the display parallel to the axis. The patent does not say this for this embodiment.
  For embodiments 1 and 2 it follows from the printed angles.
- Aperture: the patent prints a cone of 14.4 degrees (F-number about 4) for the light that the lens
  takes from the display. The number is the sine of half of it.
- Check: rays were traced from the display to the screen. The spots on the screen are 0.6 to 1.4 mm
  (rms diameter), which is 7 to 16 thousandths of a mm on the display.
- Only one side of the field is used: the display stands beside the axis. The patent does not print
  where. Field: the lens is sharp for object heights up to about 23 mm, which was found by tracing.
- The table was read by an AI from the text of the patent and traced before it was taken.
