# Four freeform mirrors for a projector, square picture of 1.83 m, entrance pupil 27 x 6.75 mm

- lens: US7016124B2/example-2
- source: US7016124B2
- example: numerical example 2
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
- Stop: surface 1, diameter 27 in x and 6.75 in y.
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.71), (0, -7.71), (7.71, 0), (7.71, 7.71),
  (7.71, -7.71).
- Wavelengths: 0.54607 um. The main one is 0.54607 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -28.5297878 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 29.1163166 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -32.3383173 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2309.1699447 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0011477 | 0.0044453 | 0.0093197 | 0.010238 |
| x^0 y^2 | -5.956200E-04 | 0.0048676 | 0.011579 | 0.009132 |
| x^2 y^1 | 3.598200E-05 | 2.869800E-05 | -4.190700E-04 | -8.476600E-06 |
| x^0 y^3 | 4.877300E-05 | 4.720600E-05 | -8.909600E-05 | -9.770000E-06 |
| x^4 y^0 | 2.512800E-07 | 1.486300E-07 | -8.260600E-06 | 6.475200E-07 |
| x^2 y^2 | 7.761700E-07 | -1.040100E-07 | -2.106900E-05 | 1.054400E-06 |
| x^0 y^4 | 1.110800E-06 | -1.120200E-07 | -1.946000E-05 | 5.050700E-07 |
| x^4 y^1 | -5.760800E-09 | -1.729400E-08 | -3.229400E-07 | -9.105200E-10 |
| x^2 y^3 | -1.443700E-08 | -1.852000E-08 | -6.261700E-07 | -6.480900E-09 |
| x^0 y^5 | 1.019900E-08 | -1.006000E-08 | -3.290600E-07 | -1.428600E-09 |
| x^6 y^0 | -1.028400E-11 | 3.921900E-12 | 7.587300E-09 | 2.581200E-10 |
| x^4 y^2 | -1.631200E-10 | 2.209700E-10 | 1.118000E-07 | 7.830200E-10 |
| x^2 y^4 | -3.447900E-09 | -1.552500E-09 | 4.694700E-09 | 3.133600E-10 |
| x^0 y^6 | 4.543300E-10 | 8.127100E-10 | 9.500600E-08 | 2.574500E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -17.998 | 0 | 0 | decenter first |
| 4 | 0 | -9.2682798 | 2.008 | 0 | 0 | decenter first |
| 6 | 0 | -10.600807 | -6.011 | 0 | 0 | decenter first |
| 8 | 0 | -15.784823 | -13.008 | 0 | 0 | decenter first |
| 10 | 0 | -533.491495 | -12.391 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 7.71) and (0, -7.71) | 914.4 | mm | 4 | printed | size of the image surface in the text |
| x1 | half of the picture along x, x of the middle ray | field (7.71, 0) | 914.4 | mm | 4 | printed | size of the image surface in the text |

## Printed but not compared

- Curves of the distortion and of the lateral aberrations in figures of the patent.
- Focal lengths of 138.57 mm (x) and 154.44 mm (y).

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
- Check: the light was traced to the screen for all these fields. It meets within 0.51 to 1.99 mm
  (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
