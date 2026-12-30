# Lens for a very flat rear projection screen of 100 inches, F/2.5

- lens: US6771427B1/embodiment-6
- source: US6771427B1
- example: Embodiment 6, tables 17 and 18 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.5
- numerical_aperture: 0.2002
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector that stands close to its screen and throws the picture up at a steep angle,
by NEC, from the patent "Imaging optical system". Eight glass lenses, a flat mirror, one aspheric
mirror and another flat mirror behind the screen, so the cabinet can be thin. All curved parts share
one axis, but only the light from one side of the axis is used. A display of 0.7 inches fills a
screen of 100 inches.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 45.62 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.2002.
- Field: object heights up to 14.
- The middle of the light cone at the object is parallel to the axis.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 118.08 | 8.8 | 1.61272 / 58.6 |  |
| 2 | sphere | -71.33 | 0.1 | air |  |
| 3 | sphere | 54.78 | 18 | 1.61272 / 58.6 |  |
| 4 | sphere | -98.49 | 1.5 | 1.71736 / 29.5 |  |
| 5 | even asphere | 57.02 | 28.05 | air | asphere |
| 6 | sphere | 216.13 | 1.5 | 1.68893 / 31.2 |  |
| 7 | sphere | 45.58 | 12 | 1.61272 / 58.6 |  |
| 8 | sphere | -112.64 | 55.48 | air |  |
| 9 | sphere | 254.11 | 12 | 1.61272 / 58.6 |  |
| 10 | sphere | -88.77 | 0.1 | air |  |
| 11 | sphere | 55.71 | 34.13 | 1.697 / 48.5 |  |
| 12 | sphere | 31.9 | 14.44 | air |  |
| 13 | sphere | -27.54 | 3 | 1.64048 / 59.75 |  |
| 14 | even asphere | -233.03 | 80 | air | asphere |
| 15 | sphere | infinity | -200 | mirror | flat mirror |
| 16 | even asphere | -162.77 | 350 | mirror | asphere |
| 17 | sphere | infinity | -400 | mirror | flat mirror |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0.419 | 1.7575E-06 | 3.5104E-09 | -3.54E-11 | 1.5737E-13 | -1.442E-17 | -1.342E-18 | -5.226E-22 | 1.2545E-23 | 1.3186E-27 | -2.159E-29 | -1.949E-31 | 3.7569E-34 |
| 14 | 8.885 | 4.0485E-07 | -1.145E-09 | 1.0964E-11 | -5.92E-14 | 1.5071E-16 | -1.13E-19 | -2.508E-22 | 5.6635E-25 | -2.991E-28 | -5.579E-32 | -2.847E-35 | 7.8403E-38 |
| 16 | -6.765 | 5.1924E-09 | -8.162E-14 | 8.1952E-19 | -4.057E-24 | 8.0087E-30 | -1.885E-34 | 2.0596E-39 | 1.7805E-45 | 1.2608E-50 | -7.973E-55 | -5.713E-60 | 6.6673E-65 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| screen_scale | image height divided by object height, middle ray, without sign | object height 10 mm | 142.9 |  | 4.3 | printed | text: 0.7 inch display, 100 inch screen |

## Printed but not compared

- The places where the light converges (table 3) and the values of the conditions (table 4).
- Distortion: printed only as an upper limit.

## Notes

- Path of the light: the table starts at the display and ends at the screen. The middle ray of each
  point leaves the display parallel to the axis. The patent does not say this for this embodiment.
  For embodiments 1 and 2 it follows from the printed angles.
- Aperture: the patent prints a cone of 23.1 degrees (F-number about 2.5) for the light that the
  lens takes from the display. The number is the sine of half of it.
- Check: rays were traced from the display to the screen. The spots on the screen are 1.1 to 2.2 mm
  (rms diameter), which is 8 to 15 thousandths of a mm on the display.
- Only one side of the field is used: the display stands beside the axis. The patent does not print
  where. Field: the lens is sharp for object heights up to about 14 mm, which was found by tracing.
- Misprint: the patent prints 1.56883 / 56.00 for surfaces 1, 3, 7 and 9. With this index there is
  no picture on the screen. With the glass that embodiment 1 has at the same four places, 1.61272 /
  58.60, the picture is sharp over the whole field and 143 times as large as the display, as the
  patent says. So that glass is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
