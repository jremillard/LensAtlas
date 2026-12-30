# Four freeform mirrors for a projector, square picture of 1.83 m, entrance pupil 27 x 13.5 mm

- lens: US7016124B2/example-1
- source: US7016124B2
- example: numerical example 1
- type: projection lens
- elements: 0
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 10.8
- wavelength_um: 0.54607
- reading: AI

## Description

The mirror part of a projector. Ordinary lenses in front of it, which the patent does not give,
form a picture in space. Four curved mirrors in air throw it onto a screen 2.4 m away, large and
without distortion, although they stand beside the way of the light. The opening is narrower in
one direction, which makes the mirrors smaller. By Canon, from the patent "Image-formation optical
system and optical apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the places Y, Z of the surfaces and angles from one surface to the next. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object: a sphere with the radius 400 around the middle of surface 1, behind it. Every bundle of
  light converges towards one point of this sphere.
- Stop: surface 1, diameter 27 in x and 13.5 in y.
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.71), (0, -7.71), (7.71, 0), (7.71, 7.71),
  (7.71, -7.71).
- Wavelengths: 0.54607 um. The main one is 0.54607 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 53 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -41.4229483 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 41.4227184 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -46.5778925 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2278.1763135 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0011272 | 0.0021859 | 0.0069337 | 0.0063995 |
| x^0 y^2 | -6.692900E-04 | 0.002443 | 0.0050704 | 0.00587 |
| x^2 y^1 | 2.263900E-05 | 3.996900E-05 | 4.635000E-06 | -5.540900E-06 |
| x^0 y^3 | 1.994200E-05 | 2.917800E-05 | -2.320900E-05 | -4.519300E-06 |
| x^4 y^0 | 8.362900E-08 | 4.158200E-08 | -1.852700E-06 | 1.787300E-07 |
| x^2 y^2 | 3.685800E-07 | -7.436200E-08 | -4.745500E-06 | 3.339400E-07 |
| x^0 y^4 | 3.523800E-07 | -9.434400E-09 | -2.592500E-06 | 1.305400E-07 |
| x^4 y^1 | 2.282600E-09 | -6.681300E-10 | -3.141300E-08 | -6.427900E-10 |
| x^2 y^3 | -1.485200E-09 | -9.428500E-09 | -1.752000E-07 | -9.288000E-10 |
| x^0 y^5 | -4.054600E-09 | -7.405800E-09 | -1.020000E-07 | -5.476700E-11 |
| x^6 y^0 | 9.370400E-12 | 4.686900E-12 | 6.081900E-10 | 2.397700E-11 |
| x^4 y^2 | -2.662200E-11 | 3.872500E-11 | 3.903600E-09 | 6.520600E-11 |
| x^2 y^4 | -3.653400E-10 | -1.373000E-10 | -2.807200E-10 | 3.414600E-11 |
| x^0 y^6 | -3.649200E-10 | -9.069400E-11 | 1.625000E-09 | 1.276100E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -23 | 0 | 0 | decenter first |
| 4 | 0 | -17.582487 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -17.5829008 | -7.001 | 0 | 0 | decenter first |
| 8 | 0 | -26.8936504 | -14 | 0 | 0 | decenter first |
| 10 | 0 | -653.2945458 | -9.399 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 7.71) and (0, -7.71) | 914.4 | mm | 4 | printed | size of the image surface in the text |
| x1 | half of the picture along x, x of the middle ray | field (7.71, 0) | 914.4 | mm | 4 | printed | size of the image surface in the text |

## Printed but not compared

- Curves of the distortion and of the lateral aberrations in figures of the patent.
- Focal lengths of 137.24 mm (x) and 154.87 mm (y).

## Notes

- The light comes from a lens part that is not given. The patent says that the object is a sphere
  of 400 mm radius around the middle of the stop. The picture is sharp only if this sphere lies
  behind the stop, so that the light converges. An object in front of the stop gives a blur of
  half a meter.
- The angles are printed as turns from one surface to the next. The tilts here follow from the
  places of the surfaces with the law of reflection, and they agree with the printed ones within
  0.01 degrees. The image plane is tilted by the printed 25.4 degrees from the plane at right
  angles to the middle ray: then the picture is a square of the printed size.
- The z axis of every second mirror points against the light.
- Check: the light was traced to the screen for all these fields. It meets within 0.59 to 1.76 mm
  (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
