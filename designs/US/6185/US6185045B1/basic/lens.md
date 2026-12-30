# Eyepiece for a head-worn display with a freeform prism, 21.07 mm

- lens: US6185045B1/basic
- source: US6185045B1
- example: Basic numerical data, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 21.07
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with free curved faces folds the
light and works as the magnifier. The table runs backwards, from the eye to the display. By
Olympus, from the patent "Image display apparatus with mechanism for modifying the appearance of
the periphery of a display device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.35), (0, -11.35), (15, 0), (15, 11.35),
  (15, -11.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.143 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 6.6735449 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -10.0826728 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 5.9335354 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 5.6543957 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.0047615 | -0.011006 | -0.0047615 |
| x^0 y^2 | -0.0022539 | -0.0091711 | -0.0022539 |
| x^2 y^1 | -7.428400E-05 | 7.482200E-06 | -7.428400E-05 |
| x^0 y^3 | -6.811100E-05 | -2.953300E-05 | -6.811100E-05 |
| x^4 y^0 | -1.495000E-05 | -5.525700E-06 | -1.495000E-05 |
| x^2 y^2 | -9.924000E-06 | -6.178800E-06 | -9.924000E-06 |
| x^0 y^4 | 9.007300E-07 | 8.018400E-07 | 9.007300E-07 |
| x^4 y^1 | -6.403900E-07 | 5.630800E-08 | -6.403900E-07 |
| x^2 y^3 | -2.339600E-07 | 6.410900E-08 | -2.339600E-07 |
| x^0 y^5 | 6.048600E-08 | -6.590000E-08 | 6.048600E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.06 | -14.55 | 0 | 0 | decenter first |
| 4 | 0 | -8.4764086 | 30.95 | 0 | 0 | decenter first |
| 6 | 0 | 3.8373709 | -30.95 | 0 | 0 | decenter first |
| 8 | 0 | 7.5360389 | -60.44 | 0 | 0 | decenter first |
| 10 | 0 | -1.3030404 | 13.98 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.049 mm (rms diameter).
- Focal length: the patent prints none for this example. 21.07 mm was traced with a ray close to
  the axial ray (in y it is 21.41 mm).
- A face that is used more than once has a row for each pass.
- The patent has three more tables, for the left, lower and upper edge of the picture. There a
  small cylindrical lens in front of the edge of the display blurs the frame of the picture on
  purpose. They are not read.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
