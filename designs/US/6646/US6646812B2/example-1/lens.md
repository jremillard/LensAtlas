# Eyepiece for a head-worn display, a lens and a freeform prism, 21.1 mm, 30 x 22.7 degrees

- lens: US6646812B2/example-1
- source: US6646812B2
- example: Numerical example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 21.1
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a small display worn on the head. A lens stands between the eye and a plastic
prism with free curved faces, a very thin gap in front of the prism. The light is thrown to and
fro inside the prism. The table runs backwards, from the eye to the display. By Olympus Optical
Co., Ltd., from the patent "De-centered optical system and optical apparatus equipped therewith".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and the angles alpha, beta, gamma, from
  the middle of the pupil. The shifts, tilts and distances here were calculated from these
  numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_2 (x), C_3 (y), C_4 (x²), C_5 (xy), C_6
  (y²), C_7 (x³), C_8 (x² y) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.35), (0, -11.35), (15, 0), (15, 11.35),
  (15, -11.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.36 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 4.685176 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -230.69 | 0.0935691 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -230.69 | 6.0217796 | 1.5254 / 56.2 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -8.5602602 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -230.69 | 5.3826701 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 6.4861481 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 9 | surface 13 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.016721 | -0.0064348 | -0.0064264 |
| x^0 y^2 | 0.015309 | -0.0068583 | -0.013499 |
| x^2 y^1 | -5.308600E-05 | -1.489500E-05 | 3.257000E-04 |
| x^0 y^3 | 2.080500E-04 | 6.658200E-05 | -5.324500E-05 |
| x^4 y^0 | 3.633300E-06 | 2.307200E-07 | 7.034900E-05 |
| x^2 y^2 | 1.429000E-05 | 1.276800E-06 | 1.884600E-04 |
| x^0 y^4 | -1.051400E-06 | -9.356200E-07 | 8.892100E-05 |
| x^4 y^1 | -4.868000E-07 | -1.554700E-07 | 3.707800E-07 |
| x^2 y^3 | 7.453800E-07 | 2.229500E-07 | -1.391100E-05 |
| x^0 y^5 | -1.244100E-07 | 1.023600E-07 | -7.236500E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -5.14 | 0 | 0 | decenter first |
| 4 | 0 | 3.8658021 | -15.52 | 0 | 0 | decenter first |
| 6 | 0 | -0.0352822 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -6.4493698 | 32.93 | 0 | 0 | decenter first |
| 10 | 0 | 2.1396603 | -32.93 | 0 | 0 | decenter first |
| 12 | 0 | 5.7720761 | -51.83 | 0 | 0 | decenter first |
| 14 | 0 | -0.8163228 | -172.58 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 21.1 | mm | 0.21 | printed | table of the conditions, Fx |
| f_y | focal length in y | the same in y | 20.87 | mm | 0.21 | printed | table of the conditions, Fy |
| center | place where the ray through the middle of the pupil, straight ahead, meets the display, distance from its middle | (0, 0) | 0 | mm | 0.05 | printed | place of the image in the table |
| height_x | half width of the display | (15, 0) | 5.63 | mm | 0.28 | printed | text, size of the display |
| height_y | half height of the display, sign left out | (0, 11.35) | 4.225 | mm | 0.21 | printed | text, size of the display |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye,
  as the table says, so the light traced backwards from the eye runs together towards a point
  behind surface 1.
- A face that is used more than once has a row for each pass.
- Check: rays were traced to the display for all fields. They meet within 0.002 to 0.005 mm (rms
  diameter).
- The text also prints a place "Dec7" for example 1 without a surface next to it. It is the place
  of the display.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
