# Eyepiece for a head-worn display, a lens and a freeform prism, 12.45 mm, 18 x 13.5 degrees

- lens: US6646812B2/example-2
- source: US6646812B2
- example: Numerical example 2, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 12.45
- half_field_deg: 11.2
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 6.75), (0, -6.75), (9, 0), (9, 6.75), (9,
  -6.75).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23 | air | stop, surface 1 in the patent |
| 2 | sphere | 193.73 | 2.8 | 1.5254 / 56.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | even asphere | -43.95 | 0.1126853 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | -43.95 | 4.7905088 | 1.5254 / 56.2 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -8.1178748 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | even asphere | -43.95 | 2.9517643 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | 1.96 | air | virtual plane, only a place in the table, surface 8 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 1.342100E-05 | -1.021000E-07 |
| 6 | 0 | 1.342100E-05 | -1.021000E-07 |
| 10 | 0 | 1.342100E-05 | -1.021000E-07 |

| term | surface 8 | surface 12 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.016396 | 0.0016353 |
| x^0 y^2 | -0.017516 | -0.073656 |
| x^2 y^1 | -1.480800E-05 | 0.0034549 |
| x^0 y^3 | 1.221800E-04 | -9.349400E-06 |
| x^4 y^0 | -3.205600E-06 | -1.329800E-05 |
| x^2 y^2 | -5.844700E-06 | -3.078000E-05 |
| x^0 y^4 | -5.057800E-06 |  |
| x^4 y^1 | 1.313100E-08 | 5.135000E-06 |
| x^2 y^3 | 4.817000E-08 | -6.593100E-06 |
| x^0 y^5 | 2.881700E-08 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.47 | -29.91 | 0 | 0 | decenter first |
| 5 | 0 | -0.0648231 | 0 | 0 | 0 | decenter first |
| 7 | 0 | -6.7935724 | 42.38 | 0 | 0 | decenter first |
| 9 | 0 | 1.7893321 | -42.38 | 0 | 0 | decenter first |
| 11 | 0 | 4.2086919 | -50.06 | 0 | 0 | decenter first |
| 13 | 0 | 0 | -7.26 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 12.45 | mm | 0.12 | printed | table of the conditions, Fx |
| f_y | focal length in y | the same in y | 12.92 | mm | 0.13 | printed | table of the conditions, Fy |
| center | place where the ray through the middle of the pupil, straight ahead, meets the display, distance from its middle | (0, 0) | 0 | mm | 0.05 | printed | place of the image in the table |
| height_x | half width of the display | (9, 0) | 1.93 | mm | 0.097 | printed | text, size of the display |
| height_y | half height of the display, sign left out | (0, 6.75) | 1.45 | mm | 0.072 | printed | text, size of the display |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye,
  as the table says, so the light traced backwards from the eye runs together towards a point
  behind surface 1.
- A face that is used more than once has a row for each pass.
- Check: rays were traced to the display for all fields. They meet within 0.011 to 0.017 mm (rms
  diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
