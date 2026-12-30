# Projector lens with a folded path and one curved mirror, 7.9 mm, F/4, throw 0.45 m

- lens: US6771427B1/embodiment-3
- source: US6771427B1
- example: Embodiment 3, tables 11 and 12 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.9
- f_number: 4
- numerical_aperture: 0.1253
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector that stands close to its screen and throws the picture up at a steep angle,
by NEC, from the patent "Imaging optical system". Six glass lenses, a flat mirror and one aspheric
mirror. All parts share one axis, but only the light from one side of the axis is used. A display of
0.9 inches fills a screen of 60 inches from a distance of 45 cm, with light that leans up to 64.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 64 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1253.
- Field: object heights up to 22.
- The middle of the light cone at the object is parallel to the axis.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 58.19 | 11 | 1.603 / 65.5 |  |
| 2 | sphere | -273.18 | 32.3 | air |  |
| 3 | even asphere | 75.74 | 9 | 1.603 / 65.5 | asphere |
| 4 | sphere | -33.9 | 1.8 | 1.74 / 31.7 |  |
| 5 | sphere | 228.46 | 67 | air |  |
| 6 | sphere | 1929.73 | 6 | 1.804 / 46.6 |  |
| 7 | sphere | -78.35 | 18.6 | air |  |
| 8 | sphere | 53.1 | 24 | 1.60311 / 60.7 |  |
| 9 | sphere | 34.61 | 15.8 | air |  |
| 10 | even asphere | -22.93 | 3 | 1.60311 / 60.7 | asphere |
| 11 | sphere | -83.73 | 100 | air |  |
| 12 | sphere | infinity | -200 | mirror | flat mirror |
| 13 | even asphere | -191.8 | 450 | mirror | asphere |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.578 | -1.0273E-06 | -6.6235E-10 | -7.2979E-13 | -6.8308E-15 | 4.2929E-17 | -1.0068E-19 | 7.3009E-23 |
| 10 | -0.228 | 1.5697E-06 | -2.242E-09 | 2.3452E-11 | -4.6973E-14 | 3.5456E-18 | 1.772E-19 | -2.0286E-22 |
| 13 | -7.226 | 4.5923E-09 | -7.5917E-14 | 8.6846E-19 | -5.1711E-24 | -1.66E-30 | 1.9636E-34 | -7.4399E-40 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length near the axis, whole system |  | 7.9 | mm | 0.06 | printed | text, embodiment 3 |
| f_first | focal length near the axis, surfaces 1 to 11 |  | 35.5 | mm | 0.15 | printed | text, embodiment 3 |
| f_mirror | focal length near the axis, surface 13 |  | -96 | mm | 0.5 | printed | text, embodiment 3 |
| screen_scale | image height divided by object height, middle ray, without sign | object height 15 mm | 66.7 |  | 2 | printed | text: 0.9 inch display, 60 inch screen |

## Printed but not compared

- The places where the light converges (table 3) and the values of the conditions (table 4).
- Distortion: printed only as an upper limit.

## Notes

- Path of the light: the table starts at the display and ends at the screen. The middle ray of each
  point leaves the display parallel to the axis. The patent does not say this for this embodiment.
  For embodiments 1 and 2 it follows from the printed angles.
- Aperture: the patent prints a cone of 14.4 degrees (F-number about 4) for the light that the lens
  takes from the display. The number is the sine of half of it.
- Check: rays were traced from the display to the screen. The spots on the screen are 0.3 to 1.4 mm
  (rms diameter), which is 4 to 22 thousandths of a mm on the display.
- Only one side of the field is used: the display stands beside the axis. The patent does not print
  where. Field: the lens is sharp for object heights up to about 22 mm, which was found by tracing.
- Misprint: the patent prints -450 for the last distance. The light runs to the right again after
  the second mirror, so it is 450 here, as in embodiment 6. With it the picture is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
