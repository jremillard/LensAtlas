# Viewfinder eyepiece with a relay lens, for a single-lens reflex camera, 0.8x

- lens: US6487374B1/embodiment-2
- source: US6487374B1
- example: Second embodiment, tables 5 and 7, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 47.7
- half_field_deg: 14.3
- wavelength_um: 0.54607
- reading: AI

## Description

The viewfinder of a single-lens reflex camera without a pentaprism, by Minolta. The picture on the
focusing screen is turned upright by a lens and a mirror that is part of it, the relay, which
forms a second picture. An eyepiece of three lenses, one of them with a mirror on its back, shows
it to the eye. All lens surfaces are round, but each one sits at a slant and beside the others.
The light crosses itself twice, which keeps the finder low.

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
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 16 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 95.261 | 4.7 | 1.49329 / 57.82 | r1 in the patent |
| 4 | even asphere | -14.773 | 2.9 | air | r2 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | -11.714 | 0.971341 | 1.62627 / 24.01 | r3 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | even asphere | -21.146 | 14.8310747 | air | r4 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | even asphere | 92.421 | 4.85 | 1.52729 / 56.38 | r5 in the patent |
| 11 | even asphere | -73.368 | -4.85 | mirror | mirror on the back of the lens, r6 in the patent |
| 12 | even asphere | 92.421 | -14.8304767 | air | r7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | even asphere | -7.587 | -2.0006011 | 1.52729 / 56.38 | r8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | even asphere | 26.178 | 14.8426016 | mirror | mirror on the back of the lens, r9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | even asphere | -16.532 | 20.8906916 | air | r10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 7.970000E-05 | -2.020000E-06 | 4.350000E-08 | -4.080000E-10 | 1.500000E-12 |
| 6 | 0 | 1.540000E-04 | 1.460000E-06 | -1.330000E-08 | 9.100000E-11 | 6.080000E-14 |
| 8 | 0 | 1.310000E-04 | -1.710000E-07 | 6.000000E-09 | -4.960000E-11 | 1.310000E-13 |
| 10 | 0 | 1.290000E-05 | -1.200000E-07 | 2.180000E-10 | 5.770000E-13 | -1.470000E-15 |
| 11 | 0 | 8.540000E-06 | -3.810000E-08 | 2.690000E-11 | 1.990000E-13 | -3.000000E-16 |
| 12 | 0 | 1.290000E-05 | -1.200000E-07 | 2.180000E-10 | 5.770000E-13 | -1.470000E-15 |
| 14 | 0 | 1.120000E-04 | 3.160000E-05 | -1.520000E-06 | 3.870000E-08 | -3.300000E-10 |
| 16 | 0 | -3.390000E-05 | 3.670000E-08 | -3.010000E-11 | 2.200000E-14 | -7.110000E-17 |
| 18 | 0 | 1.230000E-04 | -9.210000E-07 | 1.000000E-09 | 6.140000E-11 | -3.130000E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.3 | 0 | 0 | 0 | decenter first |
| 5 | 0 | -1.8 | 8.648 | 0 | 0 | decenter first |
| 7 | 0 | -1.066066 | 7.951 | 0 | 0 | decenter first |
| 9 | 0 | 2.229736 | -36.052 | 0 | 0 | decenter first |
| 13 | 0 | -2.503889 | -21.587 | 0 | 0 | decenter first |
| 15 | 0 | 13.5413291 | 48.655 | 0 | 0 | decenter first |
| 17 | 0 | -11.0303979 | 3.242 | 0 | 0 | decenter first |
| 19 | 0 | -3.0089206 | -10.857 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil, straight ahead, meets the focusing screen, distance from its middle | (0, 0) | 0 | mm | 0.126 | printed | place of the screen K in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: A6 of the surface r5 (r7) is printed as 1.20E-07. The twin patent US6122454A prints
  -1.20E-07, and with that the points are sharp to 0.1 mm; with the plus sign they are blurred by
  up to 1 mm.
- The patent also gives places of the second lens for eyes that are near-sighted or far-sighted
  (tables 6 and 9). They are not entered.
- The patent traces this finder backwards, from the eye to the focusing screen, and so does this
  file. The stop is the pupil of the eye, 4 mm. The distance of the object is negative: the eye
  sees the picture 1 m in front of it (-1 diopter, as printed), so the light traced backwards from
  the eye runs together towards a point 1000 mm behind surface 1.
- The patent prints a finder magnification of 0.8 with a camera lens of 40 mm, the mean of both
  directions. The trace gives a focal length of 48.2 mm in x and 47.2 mm in y near the axis, and
  40 mm divided by these is 0.83 and 0.85. How the patent takes the mean over the field is not
  said, so the magnification is not used as an expected value.
- Field: the patent prints none. The fields here cover the middle two thirds of a 36 x 24 mm
  screen or less.
- Check: rays through the 4 mm pupil meet on the screen within 0.03 to 0.12 mm (rms diameter) for
  all fields.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
