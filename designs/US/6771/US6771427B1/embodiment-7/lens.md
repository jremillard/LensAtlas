# Projector lens with one curved mirror, 17 cm in front of the screen, F/2.5

- lens: US6771427B1/embodiment-7
- source: US6771427B1
- example: Embodiment 7, tables 19 and 20 in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.5
- numerical_aperture: 0.199
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector that stands close to its screen and throws the picture up at a steep angle,
by NEC, from the patent "Imaging optical system". Nine lenses, some of plastic, and one small,
strongly curved aspheric mirror that stands only 167 mm in front of the screen. The light meets the
screen at 63 to 77 degrees. All parts share one axis, but only the light from one side of the axis
is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 57.6 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.199.
- Field: object heights up to 13.
- The middle of the light cone at the object is parallel to the axis.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 42.02 | 13.34 | 1.4918 / 57.4 | asphere |
| 2 | sphere | -95.32 | 0.2 | air |  |
| 3 | sphere | 79.94 | 10.25 | 1.603 / 65.5 |  |
| 4 | sphere | -101.91 | 0.2 | air |  |
| 5 | sphere | -413.35 | 2 | 2.0033 / 28.27 |  |
| 6 | sphere | 34.87 | 10.37 | 1.603 / 65.5 |  |
| 7 | sphere | -1899.87 | 0.2 | air |  |
| 8 | sphere | 47.31 | 7.07 | 1.8081 / 22.8 |  |
| 9 | sphere | 216.68 | 0.2 | air |  |
| 10 | sphere | 35.36 | 2 | 1.48749 / 70.2 |  |
| 11 | even asphere | 19.06 | 70.22 | air | asphere |
| 12 | sphere | 359.84 | 8.71 | 2.0033 / 28.27 |  |
| 13 | sphere | -61.99 | 3.8 | air |  |
| 14 | sphere | -45.75 | 2.64 | 1.6393 / 44.9 |  |
| 15 | sphere | 62.36 | 15.25 | air |  |
| 16 | sphere | -40 | 3.5 | 1.4918 / 57.4 |  |
| 17 | even asphere | -45.29 | 300 | air | asphere |
| 18 | even asphere | 41.5 | -167 | mirror | asphere |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.39512 | -4.385E-06 | 1.4582E-09 | -2.2531E-13 | -8.5179E-17 | 0 | 0 | 0 | 0 | 0 |
| 11 | -0.69407 | 6.1477E-06 | -1.5904E-09 | 2.9926E-11 | -5.9717E-14 | 0 | 0 | 0 | 0 | 0 |
| 17 | 1.22499 | 1.9389E-06 | 2.5985E-10 | -4.4379E-13 | 1.5357E-15 | 0 | 0 | 0 | 0 | 0 |
| 18 | -3.55242 | -1.2694E-08 | 3.1819E-13 | -3.1329E-18 | -8.2909E-23 | 3.3215E-27 | -4.0876E-32 | 2.5544E-38 | 3.5555E-42 | -2.2263E-47 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle_low | angle of the middle ray to the normal of the screen, lower edge | object height 4.02 mm | 63 | deg | 0.5 | printed | text, embodiment 7 |
| angle_high | angle of the middle ray to the normal of the screen, upper edge | object height 12.74 mm | 77 | deg | 0.5 | printed | text, embodiment 7 |

## Printed but not compared

- The places where the light converges (table 3) and the values of the conditions (table 4).

## Notes

- Path of the light: the table starts at the display and ends at the screen. The middle ray of each
  point leaves the display parallel to the axis. The patent does not say this for this embodiment.
  For embodiments 1 and 2 it follows from the printed angles.
- Aperture: the patent prints a cone of 23 degrees (F-number about 2.5) for the light that the lens
  takes from the display. The number is the sine of half of it.
- Check: rays were traced from the display to the screen. The spots on the screen are 8.3 to 10.1 mm
  (rms diameter), which is 83 to 101 thousandths of a mm on the display.
- Only one side of the field is used: the display stands beside the axis. The patent does not print
  where. Field: the angles of 63 and 77 degrees belong to object heights of 4.0 and about 12.7 mm,
  if the display is 8.7 mm high (0.7 inches, 16:9). These heights were calculated here.
- Misprint: the patent prints A18 = 3.5555E-38 for surface 18, which would bend the edge of the
  mirror by meters. The terms around it ask for about E-42, and only with 3.5555E-42 the outer half
  of the field is sharp.
- The patent puts air in the place of the prism that joins the colors. So the axis focus is not
  perfect at F/2.5: a block of glass of about 45 mm in the first space makes the spots three times
  smaller.
- Surfaces 14 and 16 have a star like the aspheres, but the patent prints no terms for them.
- The table was read by an AI from the text of the patent and traced before it was taken.
