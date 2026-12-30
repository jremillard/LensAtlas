# Zoom lens of two freeform prisms, the second turns to zoom, 47 to 25 degrees wide

- lens: US6760164B2/example-3
- source: US6760164B2
- example: example 3
- type: zoom lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- half_field_deg: 28.8
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small camera made of only two plastic or glass blocks with curved faces. The
light is reflected twice in the first block, which makes a small picture between the blocks. The
second block pictures it again on the sensor of 3.2 x 2.4 mm. To zoom, the second block turns
about the picture in between, so that the light meets other parts of its faces. No lens moves
along the axis. By Olympus, from the patent "Optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place and the tilt of the surfaces 2 to 6 in the axes of the stop, and
  those of the later surfaces in the axes of surface 6, the place of the picture in between. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j: C4 is for x², C6 for y², C8 for x²y,
  C10 for y³ and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, diameter 1.15.
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.31), (0, -18.31), (23.68, 0), (23.68,
  18.31), (23.68, -18.31).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

| position | a9 | half field x (deg) | half field y (deg) |
|---|---|---|---|
| 1 | -10 | 23.68 | 18.31 |
| 2 | 0 | 17.18 | 13.1 |
| 3 | 15.14 | 12.5 | 9.45 |

Position 1 is the wide end, 3 the telephoto end. a9 is the tilt about x of the coordinate break 9 in deg. The fields of the other positions are made in the same way from their half fields.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 10 | 1.4924 / 57.6 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -7.8393778 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 11.0865544 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 4 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 3.33 | air | place of the image in between, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 18.1672722 | 1.4924 / 57.6 | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -13.2517506 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 9.5810533 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 2.0599969 | air | surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 | surface 18 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.1532 | 0.018216 | 0.020578 | 0.016882 | 0.059069 | 0.0051683 | 0.019549 | -0.088129 |
| x^0 y^2 | -0.21996 | -0.026061 | -0.011913 | -0.092842 | -2.989300E-04 | -0.012134 | 0.012856 | 0.058889 |
| x^2 y^1 |  | 0.0025274 | -7.128500E-04 |  |  | -7.320100E-04 | -9.715300E-04 |  |
| x^0 y^3 |  | 2.278900E-04 | 5.696700E-04 |  |  | -3.190800E-04 | -6.666100E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 5 | 0 | -3.2471766 | -45 | 0 | 0 | decenter first |
| 7 | 0 | 4.5922012 | -22.5 | 0 | 0 | decenter first |
| 9 | 0 | 0 | a9 | 0 | 0 | decenter first |
| 11 | 0 | 0 | -17.17 | 0 | 0 | decenter first |
| 13 | 0 | -3.6665268 | 26.83 | 0 | 0 | decenter first |
| 15 | 0 | 3.6582108 | 47.87 | 0 | 0 | decenter first |
| 17 | 0 | -6.0849008 | 32.37 | 0 | 0 | decenter first |
| 19 | 0 | -0.0035954 | 0.1 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx_1 | focal length for angles in x: shift of the middle ray on the image divided by the slope of the light | position 1, middle of the field | 4.769 | mm | 0.25 | printed | table of Fx and Fy |
| fy_1 | focal length for angles in y: shift of the middle ray on the image divided by the slope of the light | position 1, middle of the field | 3.782 | mm | 0.52 | printed | table of Fx and Fy |
| fx_2 | focal length for angles in x: shift of the middle ray on the image divided by the slope of the light | position 2, middle of the field | 5.79 | mm | 0.1 | printed | table of Fx and Fy |
| fy_2 | focal length for angles in y: shift of the middle ray on the image divided by the slope of the light | position 2, middle of the field | 5.368 | mm | 0.13 | printed | table of Fx and Fy |
| fx_3 | focal length for angles in x: shift of the middle ray on the image divided by the slope of the light | position 3, middle of the field | 7.097 | mm | 0.54 | printed | table of Fx and Fy |
| fy_3 | focal length for angles in y: shift of the middle ray on the image divided by the slope of the light | position 3, middle of the field | 6.532 | mm | 1 | printed | table of Fx and Fy |

## Printed but not compared

- Curves of the lateral aberrations and drawings of the distortion in figures of the patent.
- F-numbers: they are the focal length of the table divided by the 1.15 mm of the stop.

## Notes

- The headings of the tables of field angles and focal lengths are printed in the order telephoto,
  standard, wide-angle, but the numbers run from wide-angle to telephoto.
- The number that the patent calls focal length in its other table (3.65 to 7.22 mm) is half the
  picture width divided by the tangent of the half field.
- Only the tilt of surface 6 changes. All later surfaces, the image too, turn with it.
- Check, position 1: light that fills the stop meets on the image within 0.030 to 0.125 mm (rms
  diameter), at the middle, the edges and the corners. The half picture measures 1.65 x 1.25 mm,
  the sensor 1.6 x 1.2 mm.
- Check, position 2: light that fills the stop meets on the image within 0.036 to 0.068 mm (rms
  diameter), at the middle, the edges and the corners. The half picture measures 1.58 x 1.16 mm,
  the sensor 1.6 x 1.2 mm.
- Check, position 3: light that fills the stop meets on the image within 0.016 to 0.057 mm (rms
  diameter), at the middle, the edges and the corners. The half picture measures 1.58 x 1.18 mm,
  the sensor 1.6 x 1.2 mm.
- Small distortions of the picture are left in the design. FIGS. 14 to 16 of the patent show them
  for example 4.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
