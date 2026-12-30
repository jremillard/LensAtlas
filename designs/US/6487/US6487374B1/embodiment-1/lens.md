# Viewfinder eyepiece with a relay lens, for a single-lens reflex camera, 0.8x

- lens: US6487374B1/embodiment-1
- source: US6487374B1
- example: First embodiment, tables 3 and 4, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 46.9
- half_field_deg: 14.3
- wavelength_um: 0.54607
- reading: AI

## Description

The viewfinder of a single-lens reflex camera without a pentaprism, by Minolta. The picture on the
focusing screen is turned upright by one lens with a mirror on its back, the relay, which forms a
second picture. An eyepiece of three lenses, one of them with a mirror on its back, shows it to
the eye. All lens surfaces are round, but each one sits at a slant and beside the others. The
light crosses itself twice, which keeps the finder low.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X (along the light at the eye) and Z (up) with an
  angle, all from the pupil of the eye, or the distance along the axis of the surface before. The
  shifts, tilts and distances here were calculated from these numbers. Surfaces whose direction
  points against z in the patent are turned round here, so their radius and aspheric terms have
  the other sign.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- The index is for the e line (546.07 nm), the Abbe number for the d line.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8), (0, -8), (12, 0), (12, 8), (12, -8).
- Wavelengths: 0.54607 um. The main one is 0.54607 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15.434 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -4677.22 | 6.048 | 1.52729 / 56.38 | r1 in the patent |
| 4 | even asphere | -15.417 | 0.1679602 | air | r2 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | -15.018 | 0.485 | 1.62627 / 24.01 | r3 in the patent |
| 7 | even asphere | -22.275 | 18.3824032 | air | r4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | -171.546 | 4.504 | 1.52729 / 56.38 | r5 in the patent |
| 10 | even asphere | -58.021 | -4.504 | mirror | mirror on the back of the lens, r6 in the patent |
| 11 | even asphere | -171.546 | -14.1879361 | air | r7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | even asphere | -10.397 | -9.711 | 1.52729 / 56.38 | r8 in the patent |
| 14 | even asphere | 55.109 | 9.711 | mirror | mirror on the back of the lens, r9 in the patent |
| 15 | even asphere | -10.397 | 23.3002086 | air | r10 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -4.270000E-06 | 2.900000E-07 |
| 4 | 0 | -3.450000E-05 | 5.660000E-07 |
| 6 | 0 | 2.890000E-05 | 4.260000E-07 |
| 7 | 0 | 5.280000E-05 | 2.830000E-07 |
| 9 | 0 | 5.130000E-05 | -2.840000E-07 |
| 10 | 0 | 1.530000E-05 | -8.120000E-08 |
| 11 | 0 | 5.130000E-05 | -2.840000E-07 |
| 13 | 0 | 1.220000E-04 | 1.990000E-06 |
| 14 | 0 | -6.420000E-05 | -1.220000E-06 |
| 15 | 0 | 1.220000E-04 | 1.990000E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -4.848 | -5.104 | 0 | 0 | decenter first |
| 5 | 0 | -0.8282799 | 2.776 | 0 | 0 | decenter first |
| 8 | 0 | 0.5620683 | -13.253 | 0 | 0 | decenter first |
| 12 | 0 | -8.6468725 | 5.795 | 0 | 0 | decenter first |
| 16 | 0 | -13.1719657 | 9.786 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil, straight ahead, meets the focusing screen, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the screen K in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: A6 of the surface r5 (r7) is printed as -2.84E-08. The twin patent US6122454A prints
  -2.84E-07, and with that the light at the edge of the field meets within 0.2 mm instead of 1.2
  mm.
- The patent traces this finder backwards, from the eye to the focusing screen, and so does this
  file. The stop is the pupil of the eye, 4 mm. The distance of the object is negative: the eye
  sees the picture 1 m in front of it (-1 diopter, as printed), so the light traced backwards from
  the eye runs together towards a point 1000 mm behind surface 1.
- The patent prints a finder magnification of 0.8 with a camera lens of 40 mm, the mean of both
  directions. The trace gives a focal length of 48.2 mm in x and 45.7 mm in y near the axis, and
  40 mm divided by these is 0.83 and 0.87. How the patent takes the mean over the field is not
  said, so the magnification is not used as an expected value.
- Field: the patent prints none. The fields here cover the middle two thirds of a 36 x 24 mm
  screen or less.
- Check: rays through the 4 mm pupil meet on the screen within 0.02 to 0.21 mm (rms diameter) for
  all fields.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
