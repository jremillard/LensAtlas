# Telescope whose eyepiece is an upright picture prism, freeform, 2.6x

- lens: US6008948A/example-8
- source: US6008948A
- example: Example 8, in text.md
- type: telescope, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 4.2
- wavelength_um: 0.58756
- reading: AI

## Description

A small telescope, one side of a pair of binoculars, with nothing but two plastic prisms. Their
free curved faces form the picture, turn it upright and work as the eyepiece as well. By Olympus,
from the patent "Prism optical system".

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
- Entrance pupil diameter 9.
- Fields, field angle in deg as (x, y): (0, 0), (0, 2.5), (0, -2.5), (3.35, 0), (3.35, 2.5),
  (3.35, -2.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.85 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 11.8225 | 1.5254 / 55.78 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.2554127 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | -16.3107969 | mirror | mirror inside the prism, roof, taken as a plane, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 11.8225 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 4.9537933 | air | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 11.3533182 | 1.5254 / 55.78 | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -17.8536337 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 7.3857301 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 47 | air | surface 10 in the patent |
| 19 | sphere | infinity | -1000 | air | exit pupil, the place of the eye, surface 11 in the patent |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 8 | surface 10 | surface 12 | surface 14 | surface 16 | surface 18 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0087566 | -0.0085976 | -0.0087566 | -0.0085976 | -0.012637 | -0.010519 | -0.012637 | -0.073781 |
| x^0 y^2 | -0.010238 | -0.0058544 | -0.010238 | -0.0058544 | 0.0040501 | -0.0070965 | 0.0040501 | 0.0066838 |
| x^2 y^1 | 5.837200E-04 | 1.585900E-05 | 5.837200E-04 | 1.585900E-05 | 2.964100E-04 | 2.044500E-04 | 2.964100E-04 | -0.0012206 |
| x^0 y^3 | 6.180300E-04 | 6.619300E-06 | 6.180300E-04 | 6.619300E-06 | 3.622900E-05 | 1.298400E-04 | 3.622900E-05 | -6.802200E-05 |
| x^4 y^0 | 6.920100E-05 | 1.601000E-05 | 6.920100E-05 | 1.601000E-05 | -2.556700E-06 | 2.124500E-05 | -2.556700E-06 |  |
| x^2 y^2 | -1.422000E-04 | -1.217100E-05 | -1.422000E-04 | -1.217100E-05 | 8.436600E-06 | 9.401200E-08 | 8.436600E-06 |  |
| x^0 y^4 | -1.548400E-05 | -1.708700E-06 | -1.548400E-05 | -1.708700E-06 | -1.328900E-06 | 6.795200E-06 | -1.328900E-06 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 45.0969 | 0 | 0 | decenter first |
| 5 | 0 | 9.2867036 | -115.6774 | 0 | 0 | decenter first |
| 7 | 0 | 6.8324528 | 70.5805 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 45.0969 | 0 | 0 | decenter first |
| 11 | 0 | 4.9705776 | 10.7622 | 0 | 0 | decenter first |
| 13 | 0 | -16.742894 | 27.8123 | 0 | 0 | decenter first |
| 15 | 0 | 9.511577 | -27.8123 | 0 | 0 | decenter first |
| 17 | 0 | 10.8919217 | -55.8591 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.5 | printed | place of the image in the table |
| magnification | angular magnification in x, sign left out: tangent of the angle at the exit pupil over the tangent in front | (3.35, 0) | 2.6 |  | 0.14 | printed | text, description of the examples ("about") |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- One face of the prisms is a roof of two planes. The patent gives it as one plane, and so it is
  here. The roof only swaps left and right in the picture.
- Field: the text calls 6.7 and 5 degrees half angles, but they are full angles: the printed
  angles of view behind the eyepiece are full angles too, and both agree with the printed
  magnification only this way.
- The light leaves the telescope as if it came from a virtual picture 1 m away, as the patent
  says. The image surface stands there, 1 m in front of the exit pupil, and the last thickness is
  negative.
- Check: rays were traced for all fields. In the virtual picture they meet within 4.8 to 7.3 mm
  (rms diameter), which is 4.8 to 7.3 thousandths of a radian for the eye.
- The sister patent US6278556B1 prints the same table with two other numbers: C_12 of free-form
  surface 4 as -6.7952E-06, which makes hardly any difference, and C_7 of free-form surface 5 as
  -7.8781E-02, with which the picture is less sharp.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
