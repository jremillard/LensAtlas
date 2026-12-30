# Projector lens for steep projection with three aspheric plastic or glass lenses, 15.7 mm, F/5.6

- lens: US6771427B1/embodiment-2
- source: US6771427B1
- example: Embodiment 2, tables 9 and 10 in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.7
- f_number: 5.6
- numerical_aperture: 0.0872
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projector that stands close to its screen and throws the picture up at a steep angle,
by NEC, from the patent "Imaging optical system". Two lenses of the first group and one very large
aspheric lens far in front of it do the whole work, behind the prism that joins the three colors.
All parts share one axis, but only the light from one side of the axis is used. A display of 1.3
inches fills a screen of 50 inches at 0.7 m.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Indices are at the e line (546.07 nm), Abbe numbers at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.0872.
- Field: object heights up to 29.81.
- The middle of the light cone at the object is parallel to the axis.
- Image: surface 9, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 32.44 | 1.51872 / 64.2 | prism that joins the colors |
| 2 | infinity | 104.17 | air |  |
| 3 | 114.85 | 20 | 1.59142 / 61.3 | asphere |
| 4 | -112.32 | 237 | air | asphere |
| 5 | -97.19 | 10 | 1.51872 / 64.2 | asphere |
| 6 | -543.21 | 300 | air | asphere |
| 7 | -170.55 | 15 | 1.51872 / 64.2 | asphere |
| 8 | 127.52 | 700 | air | asphere |
| 9 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.967 | -4.7621E-08 | -1.1887E-13 | -1.9196E-15 | -1.6656E-19 |
| 4 | -3.427 | -2.1521E-08 | -4.356E-12 | 2.4159E-15 | -8.8558E-19 |
| 5 | -0.961 | -3.921E-07 | 6.203E-12 | -2.0548E-15 | -6.7797E-18 |
| 6 | 38.098 | -4.6976E-09 | -1.2979E-12 | -2.7614E-15 | 3.356E-19 |
| 7 | -4.661 | -1.9806E-07 | 1.0092E-11 | -5.3323E-16 | 8.8135E-21 |
| 8 | -137.657 | -3.2553E-08 | 3.676E-13 | -2.1936E-18 | 5.1099E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length near the axis, whole system |  | 15.7 | mm | 0.06 | printed | text, embodiment 2 |
| f_first | focal length near the axis, surfaces 1 to 6 |  | 61.3 | mm | 0.25 | printed | text, embodiment 2 |
| angle_first_10 | angle of the middle ray to the axis behind surface 6 | object height 10 mm | 9.46 | deg | 0.05 | printed | table 5 |
| angle_last_10 | angle of the middle ray to the axis at the screen | object height 10 mm | 24.13 | deg | 0.05 | printed | table 6 |
| angle_first_20 | angle of the middle ray to the axis behind surface 6 | object height 20 mm | 19.49 | deg | 0.05 | printed | table 5 |
| angle_last_20 | angle of the middle ray to the axis at the screen | object height 20 mm | 40.75 | deg | 0.05 | printed | table 6 |
| angle_first_29p81 | angle of the middle ray to the axis behind surface 6 | object height 29.81 mm | 30.24 | deg | 0.05 | printed | table 5 |
| angle_last_29p81 | angle of the middle ray to the axis at the screen | object height 29.81 mm | 50.33 | deg | 0.05 | printed | table 6 |

## Printed but not compared

- The places where the light converges (table 3) and the values of the conditions (table 4).
- The other angles of tables 5 and 6.
- Distortion: printed only as an upper limit.

## Notes

- Path of the light: the table starts at the display and ends at the screen. The middle ray of each
  point leaves the display parallel to the axis. With that rule all 18 angles of tables 5 and 6 of
  the patent come out within 0.01 degrees.
- Aperture: the patent prints a cone of 10 degrees (F-number about 5.6) for the light that the lens
  takes from the display. The number is the sine of half of it.
- Check: rays were traced from the display to the screen. The spots on the screen are 0.3 to 0.4 mm
  (rms diameter), which is 8 to 10 thousandths of a mm on the display.
- Only one side of the field is used: the display stands beside the axis. The heights in table 5 run
  from 10 to 29.81 mm.
- Wavelength: the printed angles and the focal length follow only with the indices at the e line
  (546.07 nm). The patent prints the usual indices at the d line, 1.51680 and 1.58913. The table
  here has the values of the same glasses at the e line, 1.51872 (BK7) and 1.59142 (S-BAL35).
- Rays far from the axis cross the form of surface 7 more than once. The first crossing is the real
  one.
- The table was read by an AI from the text of the patent and traced before it was taken.
