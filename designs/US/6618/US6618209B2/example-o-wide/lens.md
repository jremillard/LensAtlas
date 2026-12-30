# Zoom lens of three lenses and three mirrors that change shape, wide end, example O

- lens: US6618209B2/example-o-wide
- source: US6618209B2
- example: example O, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 30.4
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for digital cameras by Olympus with three free-form lenses and three thin mirrors.
Voltages bend the mirrors, and this changes the focal length without any moving part. This file
has the lens at the wide end.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and a tilt in the axes of surface 1. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are taken as those of the d line (587.56 nm). The patent does not name the
  line.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter 1.41.
- Fields, field angle in deg as (x, y): (0, 0), (0, 19.5), (0, -19.5), (25, 0), (25, 19.5), (25,
  -19.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 0.66 | 1.5163 / 64.1 | surface 1 in the patent |
| 2 | XY polynomial | infinity | 5.62 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -3.7779226 | mirror | mirror that changes its shape, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -1.1158424 | 1.5254 / 56.2 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -2.5169661 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | -0.910023 | air | stop, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -0.8440248 | 1.5254 / 56.2 | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -8.0650609 | air | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 4.9238717 | mirror | mirror that changes its shape, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 7.943949 | mirror | mirror that changes its shape, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 2 | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 | surface 18 |
|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0092951 | -0.015539 | 0.0022236 | 0.012336 | -0.017592 | 0.017395 | -0.015934 | 0.017994 | 0.024903 |
| x^0 y^2 | 8.040900E-04 | 0.0056025 | 0.015264 | 0.0018353 | 0.0078216 | -0.0055055 | 0.0068262 | 0.012425 | 0.018053 |
| x^2 y^1 | -7.081700E-04 | -5.355100E-04 | 7.890200E-04 |  |  |  |  | 5.843900E-04 | -3.939300E-05 |
| x^0 y^3 |  |  | 5.388100E-04 |  |  |  |  | 4.953800E-04 | 2.553900E-04 |
| x^4 y^0 |  |  | -6.386800E-05 | 0.00128 | -0.0023713 | -8.233600E-04 | -0.0022743 | 1.848900E-05 | 4.146200E-05 |
| x^2 y^2 | 0.0017646 | 0.0016951 | 2.172600E-05 | 0.0030975 | 0.0019223 | -0.0029848 | -0.0028081 | -2.153400E-05 | 7.056200E-05 |
| x^0 y^4 | 4.284200E-05 | 2.309400E-04 | -7.654600E-06 | -8.265100E-04 | -6.222900E-04 | -1.157100E-04 | -3.713900E-04 | -3.677400E-05 | 4.799100E-05 |
| x^4 y^1 |  |  | -3.242500E-05 |  |  |  |  | -8.660400E-06 | -1.408800E-05 |
| x^2 y^3 |  |  | -2.627400E-06 |  |  |  |  | -1.587000E-05 | -1.876600E-05 |
| x^0 y^5 |  |  | 1.039900E-06 |  |  |  |  | 4.642400E-06 | 4.941000E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 39.68 | 0 | 0 | decenter first |
| 5 | 0 | 3.1285461 | 42.14 | 0 | 0 | decenter first |
| 7 | 0 | -0.0315552 | -17.32 | 0 | 0 | decenter first |
| 9 | 0 | 1.1340555 | 24.39 | 0 | 0 | decenter first |
| 11 | 0 | 0.0076303 | -16.28 | 0 | 0 | decenter first |
| 13 | 0 | 0.1490709 | 15.75 | 0 | 0 | decenter first |
| 15 | 0 | -1.1096366 | 20.01 | 0 | 0 | decenter first |
| 17 | 0 | -2.6113 | -130.24 | 0 | 0 | decenter first |
| 19 | 0 | -3.1886164 | 21.87 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.034 | printed | image plane of the table of example O in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 18 um rms in the middle, up to 92 um at the middle of the sides of the picture and
  up to 105 um in its corners, for the full pupil. The rays close to the axis meet -0.022 mm from
  the image plane.
- Calculated focal length 5.697 mm in x and 4.665 mm in y, none is printed.
- A misprint of surface 5 (FFS5) is corrected: C11 is printed 2.3713E-3, right is -2.3713E-3. This
  makes the picture sharp at all three settings.
- A second misprint is in the shape of the second mirror (FFS8, wide end): C17 is printed
  -8.6604E-5, right is -8.6604E-6. Without this the edge of the picture has spots of 0.3 mm.
- The mirrors change their shapes. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-o-wide, example-o-standard, example-o-tele. They are the same
  lens.
- The coefficients C4, C6, C8, C10, C11, C13, C15, C17, C19, C21 belong to x², y², x² y, y³, x⁴,
  x² y², y⁴, x⁴ y, x² y³, y⁵.
- A positive tilt of the patent turns the z axis towards +y; the sign is reversed here.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
