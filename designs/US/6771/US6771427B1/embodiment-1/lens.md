# Wide projector lens with one curved mirror, 14.7 mm, F/2.5, throw 2 m

- lens: US6771427B1/embodiment-1
- source: US6771427B1
- example: Embodiment 1, tables 7 and 8 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 14.7
- f_number: 2.5
- numerical_aperture: 0.199
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector that stands close to its screen and throws the picture up at a steep angle,
by NEC, from the patent "Imaging optical system". Eight glass lenses make a picture in the air, and
one large mirror with an aspheric surface spreads the light and corrects the distortion. All parts
share one axis, but only the light from one side of the axis is used. The mirror stands 2 m from the
screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 46.89 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.199.
- Field: object heights up to 14.17.
- The middle of the light cone at the object is parallel to the axis.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 132.14 | 8.8 | 1.61272 / 58.6 |  |
| 2 | sphere | -75.09 | 0.1 | air |  |
| 3 | sphere | 60.21 | 18 | 1.61272 / 58.6 |  |
| 4 | sphere | -117.38 | 1.5 | 1.71736 / 29.5 |  |
| 5 | even asphere | 46.92 | 50.63 | air | asphere |
| 6 | sphere | 163.32 | 1.5 | 1.68893 / 31.2 |  |
| 7 | sphere | 46.29 | 12 | 1.61272 / 58.6 |  |
| 8 | sphere | -110.33 | 27.71 | air |  |
| 9 | sphere | 278.19 | 12 | 1.61272 / 58.6 |  |
| 10 | sphere | -86.98 | 0.1 | air |  |
| 11 | sphere | 64.25 | 34.19 | 1.697 / 48.5 |  |
| 12 | sphere | 38.97 | 15.1 | air |  |
| 13 | sphere | -31.77 | 3 | 1.64048 / 59.75 |  |
| 14 | even asphere | 422.41 | 280 | air | asphere |
| 15 | even asphere | 401.49 | -2000 | mirror | asphere |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0.439 | 1.3862E-06 | 3.0821E-10 | -1.076E-11 | 6.9165E-14 | 1.0057E-16 | -1.225E-18 | -9.645E-22 | 9.673E-24 | 2.4747E-26 | -1.04E-28 | -9.141E-33 | 1.7644E-34 |
| 14 | 248.749 | 7.483E-07 | -3.29E-09 | 1.5662E-11 | -6.246E-14 | 1.3482E-16 | -1.135E-19 | -2.158E-22 | 6.7512E-25 | -1.246E-28 | -3.756E-31 | -4.071E-33 | 6.5807E-36 |
| 15 | -7.269 | -1.643E-08 | 5.1019E-13 | -8.415E-18 | 3.6849E-23 | -1.74E-28 | 5.3673E-33 | -3.25E-38 | 1.3007E-42 | 1.1514E-45 | -3.611E-51 | -1.649E-55 | -2.069E-59 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length near the axis, whole system |  | 14.7 | mm | 0.06 | printed | text, embodiment 1 |
| f_first | focal length near the axis, surfaces 1 to 14 |  | 37.1 | mm | 0.15 | printed | text, embodiment 1 |
| angle_first_3p5 | angle of the middle ray to the axis behind surface 14 | object height 3.5 mm | 5.41 | deg | 0.05 | printed | table 1 |
| angle_last_3p5 | angle of the middle ray to the axis at the screen | object height 3.5 mm | 13.38 | deg | 0.05 | printed | table 2 |
| angle_first_8 | angle of the middle ray to the axis behind surface 14 | object height 8 mm | 12.45 | deg | 0.05 | printed | table 1 |
| angle_last_8 | angle of the middle ray to the axis at the screen | object height 8 mm | 28.39 | deg | 0.05 | printed | table 2 |
| angle_first_14p17 | angle of the middle ray to the axis behind surface 14 | object height 14.17 mm | 22.48 | deg | 0.05 | printed | table 1 |
| angle_last_14p17 | angle of the middle ray to the axis at the screen | object height 14.17 mm | 43.24 | deg | 0.05 | printed | table 2 |

## Printed but not compared

- The places where the light converges (table 3) and the values of the conditions (table 4).
- The other angles of tables 1 and 2.
- Distortion: printed only as an upper limit.

## Notes

- Path of the light: the table starts at the display and ends at the screen. The middle ray of each
  point leaves the display parallel to the axis. With that rule all 16 angles of tables 1 and 2 of
  the patent come out within 0.02 degrees.
- Aperture: the patent prints a cone of 23 degrees (F-number about 2.5) for the light that the lens
  takes from the display. The number is the sine of half of it.
- Check: rays were traced from the display to the screen. The spots on the screen are 1.8 to 2.5 mm
  (rms diameter), which is 13 to 17 thousandths of a mm on the display.
- Only one side of the field is used: the display stands beside the axis. The heights in table 1 run
  from 3.5 to 14.17 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
