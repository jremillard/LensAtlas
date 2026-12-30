# Zoom viewfinder with a free-form eyepiece prism, magnification 0.49 to 1.15, example 1

- lens: US6078411A/example-1
- source: US6078411A
- example: Example 1, in text.md
- type: viewfinder, zoom, freeform prism
- elements: 6
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A whole zoom viewfinder for a camera by Olympus. Lenses in front move against each other and form
a picture inside the finder. A prism with two mirrors stands in front of this picture. Behind it a
second prism with two free-form mirrors works as part of the eyepiece. The free-form shapes
correct the errors that the tilted mirrors make.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the distance from surface to surface along the middle ray and the angle of each
  mirror against that ray. After a mirror the axis follows the reflected ray, so it turns by twice
  the angle. Angles count counterclockwise. The shifts, tilts and distances here were calculated
  from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients of z = C_5 y² + C_6 x y + C_7 x² + C_8 y³
  + C_9 x y² + C_10 x² y + C_11 x³ and so on.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 24.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

| position | d2 | d4 | d6 | half field (deg) | half field x and y (deg) |
|---|---|---|---|---|---|
| 1 | 8.896 | 0.9 | 1 | 25.00 | 22.258 x 12.586 |
| 2 | 5.053 | 1.862 | 3.364 | 17.11 | 15.043 x 8.542 |
| 3 | 1.55 | 3.963 | 5.282 | 10.59 | 9.24 x 5.274 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -19.3352 | 1 | 1.5842 / 30.5 | surface 1 in the patent |
| 2 | sphere | 8.8006 | d2 | air | surface 2 in the patent |
| 3 | even asphere | 5.4625 | 2.2 | 1.5254 / 55.8 | surface 3 in the patent |
| 4 | even asphere | -6.9319 | d4 | air | surface 4 in the patent |
| 5 | even asphere | 69.5054 | 1 | 1.5842 / 30.5 | surface 5 in the patent |
| 6 | sphere | 4.3912 | d6 | air | surface 6 in the patent |
| 7 | even asphere | 7.4331 | 3.62 | 1.5254 / 55.8 | surface 7 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -3.9739401 | mirror | mirror inside the prism, surface 8 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 3.2668333 | mirror | mirror inside the prism, surface 9 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.97 | air | surface 10 in the patent |
| 14 | sphere | infinity | 0 | air | first image, surface 11 in the patent |
| 15 | sphere | -17.9389 | 4.79 | 1.5254 / 55.8 | surface 12 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 7.9832356 | mirror | mirror inside the prism, surface 13 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 7.820601 | mirror | mirror inside the prism, surface 14 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 0.5 | air | surface 15 in the patent |
| 22 | even asphere | 172.3724 | 2.5 | 1.4924 / 57.6 | surface 16 in the patent |
| 23 | sphere | -13.7238 | 18.5 | air | surface 17 in the patent |
| 24 | sphere | infinity |  |  | stop, place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.619092 | -0.00115767 | -1.642260E-04 | 1.595920E-05 | -3.342360E-06 |
| 4 | -2.5321 | -7.432570E-04 | -1.081860E-04 | -4.414500E-07 | -1.368530E-06 |
| 5 | 104.68 | -5.306920E-04 | 1.506880E-04 | -3.793870E-05 | 3.536570E-06 |
| 7 | -2.65884 | 4.662490E-04 | 1.640760E-04 | -3.507800E-05 | 2.380710E-06 |
| 22 | -830.368 | 3.183610E-05 | -2.852900E-06 | 9.339200E-08 | -1.445910E-09 |

| term | surface 17 | surface 19 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | 0.011223 | 0.0067903 |
| x^0 y^2 | 0.005805 | 0.0034101 |
| x^2 y^1 | 2.081100E-04 | 7.721100E-05 |
| x^0 y^3 | 2.415900E-04 | 4.924200E-05 |
| x^4 y^0 | -8.337800E-06 | -1.841100E-05 |
| x^2 y^2 | -1.742700E-05 | -1.791200E-05 |
| x^0 y^4 | 3.384800E-06 | -2.579600E-06 |
| x^4 y^1 | -1.511500E-06 | -2.378800E-06 |
| x^2 y^3 | -5.618700E-06 | -9.469600E-07 |
| x^0 y^5 | 2.038100E-06 | 2.855000E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 8 | 0 | 0 | 0 | -45 | 0 | decenter first |
| 10 | 3.9739401 | 0 | 0 | -89.9999991 | 0 | decenter first |
| 12 | -3.2668333 | 0 | 0 | -45 | 0 | decenter first |
| 16 | 0 | 0 | -135 | 0 | 0 | decenter first |
| 18 | 0 | -7.9832356 | -90 | 0 | 0 | decenter first |
| 20 | 0 | -7.820601 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| axis_angle | angle under which the ray straight through the middle leaves | position 1, field (0, 0) | 0 | deg | 0.02 | printed | the table counts along the middle ray to the eye point |

## Printed but not compared

- Magnification and power at the eye: not printed. The table prints f_1/f_w, the ratio of the
  focal lengths of the first group and the objective.

## Notes

- Check: rays from an object 3 m away leave parallel at all three positions, between -0.3 and 0.3
  dioptres. The angular magnification from the rays is 0.487, 0.710 and 1.151.
- The printed pupil diameter is taken as the one at the eye, where the stop is. The table marks no
  stop.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
