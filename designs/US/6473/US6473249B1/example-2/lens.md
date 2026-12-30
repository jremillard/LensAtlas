# Folded eyepiece, one prism with three freeform mirrors, 22 mm

- lens: US6473249B1/example-2
- source: US6473249B1
- example: Example 2, in text.md
- type: eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 21.9
- half_field_deg: 11.6
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a small display in one block of plastic with five curved faces: the light goes in
through one, is reflected by three inside and goes out through the last one. The faces are tilted
and have no axis of symmetry, only a plane. By Olympus, from the patent "Prism optical system and
image pickup apparatus using the same".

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

- Object at a distance of -2000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 9.55), (0, -9.55), (6.64, 0), (6.64, 9.55),
  (6.64, -9.55).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 17.14 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 6.1549222 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -9.7953445 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 10.0538292 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -5.6069436 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -7.1964213 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0022766 | 0.0024535 | 0.010234 | -0.0092766 | -0.064508 |
| x^0 y^2 | -0.0041613 | -0.0043783 | -0.0048172 | -0.011918 | -0.063575 |
| x^2 y^1 | -8.063300E-04 | -2.492600E-04 | -2.646700E-04 | -3.295200E-05 | 1.755500E-04 |
| x^0 y^3 | 0.0010504 | 4.084200E-05 | -4.287100E-04 | -1.060300E-04 | -1.701600E-04 |
| x^4 y^0 | -7.756300E-05 | -2.998100E-05 | -1.154500E-05 | -7.378200E-06 | -2.259800E-04 |
| x^2 y^2 | 1.387800E-04 | 1.939200E-05 | -5.106600E-06 | 4.229700E-07 | -4.983500E-04 |
| x^0 y^4 | -3.454700E-05 | 3.510200E-06 | 1.953800E-06 | 6.689900E-06 | 2.934200E-04 |
| x^4 y^1 | 2.102500E-05 | 4.758700E-06 | 5.270200E-07 | 3.359500E-08 | -8.378800E-05 |
| x^2 y^3 | -4.623500E-05 | -3.533300E-06 | 4.531100E-07 | 3.784500E-07 | 3.034900E-05 |
| x^0 y^5 | -5.674200E-06 | -1.384600E-07 | 5.296600E-07 | -8.246100E-07 | -4.216100E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -7.23 | 0 | 0 | decenter first |
| 4 | 0 | -0.5086579 | 47.08 | 0 | 0 | decenter first |
| 6 | 0 | 8.9268206 | 0.22 | 0 | 0 | decenter first |
| 8 | 0 | 9.0974237 | -82.33 | 0 | 0 | decenter first |
| 10 | 0 | -4.7282115 | -27.38 | 0 | 0 | decenter first |
| 12 | 0 | -2.595943 | -19.77 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length in x | rays close to the middle ray | 21.9 | mm | 0.22 | printed | text, data of the example |
| fy | focal length in y | rays close to the middle ray | 21.9 | mm | 0.22 | printed | text, data of the example |
| height_x | image height in x | (6.64, 0) | 2.53 | mm | 0.05 | printed | text, data of the example |
| height_y | image height in y, mean of the two sides | (0, 9.55) and (0, -9.55) | 3.66 | mm | 0.05 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays with the printed aperture were traced to the image for all fields. They meet within
  0.002 to 0.023 mm (rms diameter).
- The patent traces this eyepiece backwards, from the eye to the display, and so does this file.
  The stop is the pupil of the eye. The distance of the object is negative, as printed: the eye
  sees a picture 2 m in front of it, so the light traced backwards from the eye runs together
  towards a point 2000 mm behind surface 1.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
