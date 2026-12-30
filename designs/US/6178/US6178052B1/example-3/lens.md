# Eyepiece of a camera viewfinder in two prisms with free-form faces, example 3

- lens: US6178052B1/example-3
- source: US6178052B1
- example: Numerical Example 3, in text.md
- type: viewfinder eyepiece, freeform prism
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 13.5
- wavelength_um: 0.58756
- reading: AI

## Description

The rear part of a camera viewfinder by Olympus, traced from the eye to the first image, so it
works as the eyepiece. Two prisms fold the light, with two inner mirrors each. Some faces are
free-form, so they work as lenses and correct the errors that the tilted mirrors make. A plate
stands just before the first image.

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
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 7 | 1.5163 / 64.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -8.9990265 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 6.5532164 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 1 | air | surface 5 in the patent |
| 9 | XY polynomial | infinity | 10 | 1.5163 / 64.2 | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -4 | mirror | mirror inside the prism, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 3.4641016 | mirror | mirror inside the prism, surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1 | air | surface 9 in the patent |
| 16 | sphere | infinity | 1.5 | 1.5163 / 64.2 | surface 10 in the patent |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 8 | surface 9 | surface 13 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.017486 | -5.644900E-05 | -0.010242 | 0.019752 | 1.016200E-04 |
| x^0 y^2 | 0.013954 | -0.0017229 | 0.015132 | 0.0068395 | 0.011379 |
| x^2 y^1 | 3.410100E-04 | 9.090800E-05 | -6.713800E-05 | 3.912800E-04 | -1.371200E-04 |
| x^0 y^3 | 2.204700E-04 | -6.766400E-06 | 6.197300E-04 | 3.328200E-04 | 1.909000E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 50 | 0 | 0 | decenter first |
| 5 | 0 | 10.7246222 | 15 | 0 | 0 | decenter first |
| 7 | 0 | 4.5886115 | -35 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 60 | 0 | 0 | decenter first |
| 12 | 0 | 6.9282032 | 30 | 0 | 0 | decenter first |
| 14 | 0 | 2 | -30 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.001 to 0.007 mm (rms diameter).
- The table puts the tilts 3, 4 and 5 at the surfaces 5 to 10, but the list has only four tilts.
  The third (-60 degrees) and the fourth (30 degrees) belong to the two mirrors of the second
  prism (4 and 5), and number 3 means no tilt. All rays then come together within 0.01 mm.
- Focal length: not printed. It was calculated from rays close to the axis: 38.1 mm in the
  direction y and 39.9 mm in the direction x.
- The free-form faces have no rotational symmetry. A letter K of 0 and a radius of infinity mean
  that all the shape is in the coefficients.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
