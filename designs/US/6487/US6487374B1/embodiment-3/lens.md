# Viewfinder eyepiece with a relay lens, for a single-lens reflex camera, 0.75x

- lens: US6487374B1/embodiment-3
- source: US6487374B1
- example: Third embodiment, tables 11 and 12, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 67
- half_field_deg: 14.3
- wavelength_um: 0.54607
- reading: AI

## Description

The viewfinder of a single-lens reflex camera without a pentaprism, by Minolta. The picture on the
focusing screen is turned upright by two lenses with a mirror on the last one, the relay, which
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
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 16.176 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 110.229 | 3.52 | 1.49329 / 57.82 | r1 in the patent |
| 4 | even asphere | -15.624 | 3.383 | air | r2 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | -10.138 | 1.0383185 | 1.62627 / 24.01 | r3 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | even asphere | -15.122 | 14.6550522 | air | r4 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | even asphere | 53.459 | 5.41 | 1.52729 / 56.38 | r5 in the patent |
| 11 | even asphere | -102.909 | -5.41 | mirror | mirror on the back of the lens, r6 in the patent |
| 12 | even asphere | 53.459 | -14.6150242 | air | r7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | even asphere | -8.534 | -2.51 | 1.52729 / 56.38 | r8 in the patent |
| 15 | even asphere | 102.329 | -0.5033774 | air | r9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | even asphere | -40.273 | -0.7755956 | 1.52729 / 56.38 | r10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | even asphere | 24.193 | 14.7747822 | mirror | mirror on the back of the lens, r11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | even asphere | -31.87 | 26.2528481 | air | r12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 6.830000E-05 | -2.250000E-06 | 5.590000E-08 | -6.030000E-10 | 2.640000E-12 |
| 6 | 0 | 7.080000E-05 | 1.770000E-06 | -7.470000E-09 | -8.810000E-11 | 2.650000E-12 |
| 8 | 0 | 5.570000E-05 | -2.240000E-07 | 4.600000E-09 | -1.990000E-11 | 4.870000E-14 |
| 10 | 0 | 9.420000E-06 | -1.470000E-07 | 1.520000E-10 | 1.000000E-12 | -1.530000E-15 |
| 11 | 0 | 8.301000E-06 | -4.870000E-08 | 4.970000E-11 | 1.210000E-13 | -1.130000E-18 |
| 12 | 0 | 9.420000E-06 | -1.470000E-07 | 1.520000E-10 | 1.000000E-12 | -1.530000E-15 |
| 14 | 0 | 1.070000E-05 | 5.510000E-05 | -2.620000E-06 | 6.560000E-08 | -5.690000E-10 |
| 15 | 0 | 8.260000E-05 | 1.770000E-06 | -9.770000E-09 | 1.460000E-09 | 5.360000E-12 |
| 17 | 0 | 3.340000E-06 | 9.260000E-07 | -1.480000E-08 | -4.040000E-10 | 5.290000E-12 |
| 19 | 0 | -4.440000E-05 | 4.680000E-08 | -2.940000E-11 | 2.040000E-14 | -1.220000E-16 |
| 21 | 0 | 7.550000E-05 | -9.410000E-07 | 1.400000E-09 | 5.770000E-11 | -2.760000E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.16 | 0 | 0 | 0 | decenter first |
| 5 | 0 | -1.732 | 7.342 | 0 | 0 | decenter first |
| 7 | 0 | -3.934571 | 18.715 | 0 | 0 | decenter first |
| 9 | 0 | 7.3839788 | -43.871 | 0 | 0 | decenter first |
| 13 | 0 | -2.8872877 | -22.488 | 0 | 0 | decenter first |
| 16 | 0 | -3.1232038 | 1.647 | 0 | 0 | decenter first |
| 18 | 0 | 17.1867013 | 44.407 | 0 | 0 | decenter first |
| 20 | 0 | -10.4206981 | 8.379 | 0 | 0 | decenter first |
| 22 | 0 | -1.3370973 | -14.131 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the pupil, straight ahead, meets the focusing screen, distance from its middle | (0, 0) | 0 | mm | 0.186 | printed | place of the screen K in the table |
| magnification | finder magnification: 50 mm divided by the mean focal length in x and y | rays close to the middle ray | 0.75 |  | 0.006 | printed | table 1 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The table prints the directions of r5, r8, r10 against the light. The distance 5.41 from r5 to
  r6 is counted along the light, not along the printed direction: the lens has to lie behind r5 as
  in the second embodiment. The angle of the mirror r11 is printed as -5.752 degrees, but its
  radius (-24.193) and its aspheric terms are meant for the opposite direction, as in the second
  embodiment; only then is the mirror concave. Read this way all points of the field are sharp to
  0.2 mm.
- The last surface is named r10 a second time in the table. Its aspheric terms stand under r12.
- The patent traces this finder backwards, from the eye to the focusing screen, and so does this
  file. The stop is the pupil of the eye, 4 mm. The distance of the object is negative: the eye
  sees the picture 1 m in front of it (-1 diopter, as printed), so the light traced backwards from
  the eye runs together towards a point 1000 mm behind surface 1.
- Focal length: traced near the axis, 67.0 mm in x and 67.1 mm in y.
- Field: the patent prints none. The fields here cover the middle two thirds of a 36 x 24 mm
  screen or less.
- Check: rays through the 4 mm pupil meet on the screen within 0.04 to 0.27 mm (rms diameter) for
  all fields.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
