# Eyepiece of a camera viewfinder in one prism with free-form faces, example 1

- lens: US6178052B1/example-1
- source: US6178052B1
- example: Numerical Example 1, in text.md
- type: viewfinder eyepiece, freeform prism
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 13.5
- wavelength_um: 0.58756
- reading: AI

## Description

The rear part of a camera viewfinder by Olympus, traced from the eye to the first image, so it
works as the eyepiece. One prism folds the light with two inner mirrors. Some faces are free-form,
so they work as lenses and correct the errors that the tilted mirrors make. A plate stands just
before the first image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the distance from surface to surface along the middle ray and the angle of each
  mirror against that ray. After a mirror the axis follows the reflected ray, so it turns by twice
  the angle. Angles count counterclockwise in the plane of the drawing. The shifts, tilts and
  distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients of z = C_5 y² + C_6 x y + C_7 x² + C_8 y³
  + C_9 x y² + C_10 x² y + C_11 x³ and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 5.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8.526), (0, -8.526), (10.649, 0), (10.649,
  8.526), (10.649, -8.526).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 18 | 1.5163 / 64.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | -14.0953893 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 13.5946168 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 2 | air | surface 5 in the patent |
| 9 | sphere | infinity | 1.5 | 1.5163 / 64.2 | surface 6 in the patent |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 6 | surface 8 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.026375 | 0.001269 | -0.040264 |
| x^0 y^2 | 0.020733 | 0.0057753 | 0.030592 |
| x^2 y^1 | -2.263400E-04 | 1.967400E-04 | 0.0021349 |
| x^0 y^3 | -2.558600E-06 | -5.063900E-05 | 0.0021588 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 20 | 0 | 0 | decenter first |
| 5 | 0 | 5.1303021 | 45 | 0 | 0 | decenter first |
| 7 | 0 | -6.3392739 | 25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.027 to 0.303 mm (rms diameter).
- Focal length: not printed. It was calculated from rays close to the axis: 39.6 mm in the
  direction y and 43.8 mm in the direction x.
- The free-form faces have no rotational symmetry. A letter K of 0 and a radius of infinity mean
  that all the shape is in the coefficients.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
