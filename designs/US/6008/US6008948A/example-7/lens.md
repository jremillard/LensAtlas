# Telescope whose eyepiece is an upright picture prism, freeform, 5.5x

- lens: US6008948A/example-7
- source: US6008948A
- example: Example 7, in text.md
- type: telescope, folded
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 2.7
- wavelength_um: 0.58756
- reading: AI

## Description

A small telescope, one side of a pair of binoculars. A cemented doublet is the objective. Two
plastic prisms with free curved faces turn the picture upright and work as the eyepiece as well.
By Olympus, from the patent "Prism optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as X, Y, Z and the angle alpha, from the vertex of the
  first free-form surface. A surface without them stands at the distance printed for the one
  before. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 12.
- Fields, field angle in deg as (x, y): (0, 0), (0, 1.635), (0, -1.635), (2.18, 0), (2.18, 1.635),
  (2.18, -1.635).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 40.20881 | 2.85 | 1.57135 / 53 | stop, surface 1 in the patent |
| 2 | sphere | -26.83633 | 1 | 1.62004 / 36.3 | surface 2 in the patent |
| 3 | sphere | -208.66757 | 36.4737 | air | surface 3 in the patent |
| 4 | XY polynomial | infinity | 10.3157 | 1.5254 / 55.78 | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -11.2023283 | mirror | mirror inside the prism, surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | -17.5920673 | mirror | mirror inside the prism, roof, taken as a plane, surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 10.3157 | mirror | mirror inside the prism, surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 2.9259161 | air | surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 1.5235725 | 1.5254 / 55.78 | surface 9 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -6.0294997 | mirror | mirror inside the prism, surface 10 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 8.5215646 | mirror | mirror inside the prism, surface 11 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 38.5 | air | surface 12 in the patent |
| 21 | sphere | infinity | -1000 | air | exit pupil, the place of the eye, surface 13 in the patent |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 10 | surface 12 | surface 14 | surface 16 | surface 18 | surface 20 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.010092 | 0.010537 | 0.010092 | 0.010537 | 0.01091 | 0.047151 | 0.01091 | -0.027968 |
| x^0 y^2 | 1.007500E-04 | 0.0019124 | 1.007500E-04 | 0.0019124 | 0.005426 | 0.017412 | 0.005426 | -0.0087296 |
| x^2 y^1 | -3.467900E-04 | 1.053400E-04 | -3.467900E-04 | 1.053400E-04 | -3.925000E-04 | -0.0029542 | -3.925000E-04 | 3.837900E-04 |
| x^0 y^3 | -2.021600E-05 | 1.183500E-05 | -2.021600E-05 | 1.183500E-05 | -2.819500E-05 | -2.900200E-04 | -2.819500E-05 | 5.234100E-04 |
| x^4 y^1 | -8.375900E-08 | 1.096000E-09 | -8.375900E-08 | 1.096000E-09 | 6.609500E-07 | 1.059500E-05 | 6.609500E-07 |  |
| x^2 y^3 | 1.178800E-06 | -1.009300E-06 | 1.178800E-06 | -1.009300E-06 | -3.837300E-07 | 8.239000E-07 | -3.837300E-07 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 43.7563 | 0 | 0 | decenter first |
| 7 | 0 | 10.7262682 | -117.2964 | 0 | 0 | decenter first |
| 9 | 0 | 4.8570393 | 73.5401 | 0 | 0 | decenter first |
| 11 | 0 | 0 | 43.7563 | 0 | 0 | decenter first |
| 13 | 0 | 2.801572 | 7.5578 | 0 | 0 | decenter first |
| 15 | 0 | -30.8916172 | 8.418 | 0 | 0 | decenter first |
| 17 | 0 | 30.3357614 | -8.418 | 0 | 0 | decenter first |
| 19 | 0 | 10.6420173 | -51.3141 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.5 | printed | place of the image in the table |
| magnification | angular magnification in x, sign left out: tangent of the angle at the exit pupil over the tangent in front | (2.18, 0) | 5.5 |  | 0.28 | printed | text, description of the examples ("about") |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- One face of the prisms is a roof of two planes. The patent gives it as one plane, and so it is
  here. The roof only swaps left and right in the picture.
- Field: the text calls 4.36 and 3.27 degrees half angles, but they are full angles: the printed
  angles of view behind the eyepiece are full angles too, and both agree with the printed
  magnification only this way.
- The light leaves the telescope as if it came from a virtual picture 1 m away, as the patent
  says. The image surface stands there, 1 m in front of the exit pupil, and the last thickness is
  negative.
- Check: rays were traced for all fields. In the virtual picture they meet within 1.1 to 3.8 mm
  (rms diameter), which is 1.1 to 3.8 thousandths of a radian for the eye.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
