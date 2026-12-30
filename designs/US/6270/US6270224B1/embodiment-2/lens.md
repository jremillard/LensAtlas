# Folded zoom lens with 14 freeform mirrors, 3.0x, 38.2 to 13.2 degrees

- lens: US6270224B1/embodiment-2
- source: US6270224B1
- example: embodiment 2
- type: zoom lens
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- half_field_deg: 23.4
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens only from mirrors: fourteen curved mirrors in air, in three groups. There is no glass
except for the plate in front of the sensor, so there is no color error. The second and third
group and the stop move to zoom. The mirrors are tilted and have no axis of symmetry, only a
plane. By Canon, from the patent "Optical system and optical apparatus having the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first one,
  with Z along the light that comes in. It counts tilts counterclockwise, with z to the right and
  y up. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 24, diameter 2.6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 19.1), (0, -19.1), (14.5, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Rays are aimed at the stop.
- Image: surface 43, plane.

| position | d13 | d23 | d25 | d37 | stop diameter | half field y (deg) | half field x (deg) |
|---|---|---|---|---|---|---|---|
| 1 | -18.79 | -25.13 | -10.03 | 15.37 | 2.6 | 19.1 | 14.5 |
| 2 | -27.11 | -18.66 | -9.73 | 16.92 | 2.6 | 9.8 | 7.4 |
| 3 | -31.34 | -14.09 | -9.78 | 16.63 | 2.6 | 6.6 | 4.9 |

Position 1 is the wide end, 3 the telephoto end. The spaces d are steps along Z between planes without tilt, worked out from the shifts that the patent prints. For the other positions use the fields (0, 9.8), (0, -9.8), (7.4, 0) and (0, 6.6), (0, -6.6), (4.9, 0).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | plane across the light that comes in |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -8.4732956 | mirror | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 6.6859414 | mirror | surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -8.5821352 | mirror | surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 6.9559305 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | d13 | air | plane without tilt, only for the zoom space |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 7.7281151 | mirror | surface 6 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -7.2555589 | mirror | surface 7 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 8.0113733 | mirror | surface 8 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 0 | mirror | surface 9 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | d23 | air | plane without tilt, only for the zoom space |
| 24 | sphere | infinity | 0 | air | stop, surface 10 in the patent |
| 25 | sphere | infinity | d25 | air | plane without tilt, only for the zoom space |
| 26 | coordinate break |  | 0 |  |  |
| 27 | XY polynomial | infinity | 11.1353545 | mirror | surface 11 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | XY polynomial | infinity | -9.1278648 | mirror | surface 12 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | XY polynomial | infinity | 11.4226203 | mirror | surface 13 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | XY polynomial | infinity | -9.5319304 | mirror | surface 14 in the patent |
| 34 | coordinate break |  | 0 |  |  |
| 35 | XY polynomial | infinity | 0 | mirror | surface 15 in the patent |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity | d37 | air | plane without tilt, only for the zoom space |
| 38 | coordinate break |  | 0 |  |  |
| 39 | sphere | infinity | 5.7100073 | 1.51633 / 64.15 | surface 16 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | sphere | infinity | 1.4299992 | air | surface 17 in the patent |
| 42 | coordinate break |  | 0 |  |  |
| 43 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 15 | surface 17 | surface 19 | surface 21 | surface 27 | surface 29 | surface 31 | surface 33 | surface 35 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0281931 | 0.0141392 | -0.0356762 | -0.00934471 | -0.0248531 | 0.0240374 | 0.00364565 | 0.0397496 | -0.0547985 | 0.0364645 | -6.654510E-04 | 0.0202903 | -0.00468589 | 0.00471448 |
| x^0 y^2 | -0.0180239 | -0.00690964 | -0.0169001 | -0.0115275 | -0.0185162 | 0.0143123 | -0.0180425 | 0.0265184 | -0.0313851 | 0.0120984 | 8.108060E-04 | 0.0159911 | -4.383700E-04 | 0.02025 |
| x^2 y^1 | -5.430470E-04 | 4.475560E-04 | -1.581420E-04 | 0.0054838 | -2.044180E-04 | -1.070250E-04 | -0.00419921 | 0.00608064 | 0.00108265 | -7.921220E-04 | 0.00147219 | 2.036980E-04 | 3.191650E-05 | -0.0013498 |
| x^0 y^3 | 2.440180E-04 | 1.246500E-04 | 4.966280E-05 | 4.305640E-05 | 2.162400E-06 | 2.102980E-04 | -5.393150E-04 | -9.250730E-04 | -1.522010E-04 | 2.057970E-04 | 5.371280E-04 | 9.286960E-05 | -0.00135981 | -8.877250E-05 |
| x^4 y^0 | -5.191850E-04 | -0.00171792 | -9.061780E-05 | -0.00125938 | 1.516440E-04 | 1.899280E-05 | -2.252750E-05 | 3.855610E-04 | 8.448290E-06 | 8.340670E-05 | 0.00137222 | 2.877460E-05 | 7.855140E-05 | 4.348940E-05 |
| x^2 y^2 | 1.723840E-05 | 1.293930E-04 | -5.120610E-05 | -7.585840E-04 | -2.339360E-04 | -1.026030E-04 | -3.011830E-04 | -6.843330E-04 | 6.867700E-05 | -1.306720E-05 | -2.751830E-04 | 6.162470E-05 | 8.229550E-05 | 2.594310E-05 |
| x^0 y^4 | -2.328250E-05 | -2.205420E-06 | -3.112890E-05 | -1.009340E-04 | -9.493130E-06 | -7.747280E-06 | -1.093540E-04 | 1.098050E-04 | 2.700110E-05 | 1.712770E-05 | 2.586910E-05 | -1.289420E-05 | 3.861770E-05 | 2.536680E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -31.3 | 0 | 0 | decenter first |
| 4 | 0 | -5.1587751 | 16.32 | 0 | 0 | decenter first |
| 6 | 0 | -7.3168496 | 16.79 | 0 | 0 | decenter first |
| 8 | 0 | -5.1336299 | 14.86 | 0 | 0 | decenter first |
| 10 | 0 | -7.1240319 | 14.51 | 0 | 0 | decenter first |
| 12 | 0 | 0 | -31.18 | 0 | 0 | decenter first |
| 14 | 0 | 0 | -36.09 | 0 | 0 | decenter first |
| 16 | 0 | 5.6277115 | 1.69 | 0 | 0 | decenter first |
| 18 | 0 | 5.6345598 | 6.52 | 0 | 0 | decenter first |
| 20 | 0 | 4.8575301 | -1.68 | 0 | 0 | decenter first |
| 22 | 0 | 0 | 29.56 | 0 | 0 | decenter first |
| 26 | 0 | 0 | 35.72 | 0 | 0 | decenter first |
| 28 | 0 | -8.0170805 | -14.55 | 0 | 0 | decenter first |
| 30 | 0 | -10.9879472 | -17.57 | 0 | 0 | decenter first |
| 32 | 0 | -7.3272263 | -15.46 | 0 | 0 | decenter first |
| 34 | 0 | -10.6483005 | -17.94 | 0 | 0 | decenter first |
| 36 | 0 | 0 | 29.8 | 0 | 0 | decenter first |
| 38 | 0 | -0.14 | 0.06 | 0 | 0 | decenter first |
| 40 | 0 | -0.0040205 | 0 | 0 | 0 | decenter first |
| 42 | 0 | 0.0014975 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | position 1, field (0, 0) | 0 | mm | 0.04 | printed | place of the image in the table |

## Printed but not compared

- F-number 4, the same at all positions.
- Curves of the lateral aberrations in figures of the patent.

## Notes

- Check: rays were traced through the stop to the image. In the three positions they meet within
  0.021 to 0.066, 0.018 to 0.053, 0.022 to 0.050 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
| f1 | focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | position 1, ray close to the axis, in x | 5.2 | mm | 0.05 | printed | text |
| f3 | focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | position 3, ray close to the axis, in x | 15.6 | mm | 0.16 | printed | text |
