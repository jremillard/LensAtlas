# Mirror system for a rear projection television, three aspheric mirrors, F/5

- lens: US6771427B1/embodiment-5
- source: US6771427B1
- example: Embodiment 5, tables 15 and 16 in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 5
- numerical_aperture: 0.1002
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector that stands close to its screen and throws the picture up at a steep angle,
by NEC, from the patent "Imaging optical system". Only mirrors: two aspheric ones make a picture in
the air, a third one spreads the light, and a flat mirror folds the path inside the cabinet. The
prism that joins the three colors is a flat block. All mirrors share one axis, but only the light
from one side of the axis is used. A display of 1.3 inches fills a screen of 50 inches.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1002.
- Field: object heights up to 30.
- The middle of the light cone at the object is parallel to the axis.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32.44 | 1.5168 / 64.2 | prism that joins the colors |
| 2 | sphere | infinity | 142.35 | air |  |
| 3 | even asphere | -224 | -250 | mirror | asphere |
| 4 | even asphere | -306.02 | 230 | mirror | asphere |
| 5 | even asphere | 207.25 | -240 | mirror | asphere |
| 6 | sphere | infinity | 280 | mirror | flat mirror |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.069 | 1.2148E-10 | -1.2979E-12 | -6.9055E-17 | 8.8408E-20 |
| 4 | 16.832 | -1.044E-07 | 1.6437E-11 | 5.9316E-15 | -1.2979E-18 |
| 5 | -10.626 | -4.618E-09 | 5.7203E-14 | -4.1342E-19 | 1.2506E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| screen_scale | image height divided by object height, middle ray, without sign | object height 20 mm | 38.5 |  | 1.2 | printed | text: 1.3 inch display, 50 inch screen |

## Printed but not compared

- The places where the light converges (table 3) and the values of the conditions (table 4).
- Distortion: printed only as an upper limit.

## Notes

- Path of the light: the table starts at the display and ends at the screen. The middle ray of each
  point leaves the display parallel to the axis. The patent does not say this for this embodiment.
  For embodiments 1 and 2 it follows from the printed angles.
- Aperture: the patent prints a cone of 11.5 degrees (F-number about 5) for the light that the lens
  takes from the display. The number is the sine of half of it.
- Check: rays were traced from the display to the screen. The spots on the screen are 0.4 to 0.8 mm
  (rms diameter), which is 11 to 20 thousandths of a mm on the display.
- Only one side of the field is used: the display stands beside the axis. The patent does not print
  where. Field: the lens is sharp for object heights up to about 30 mm, which was found by tracing.
- The table was read by an AI from the text of the patent and traced before it was taken.
