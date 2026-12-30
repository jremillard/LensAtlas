# Eyepiece for a display worn on the head, free-form prism, 35 degrees wide, example 2

- lens: US6310728B1/example-2
- source: US6310728B1
- example: Numerical Example 2, in text.md
- type: eyepiece for a head-mounted display, freeform prism
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 21.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece by Canon for a display worn on the head, traced from the eye to the display. The light
enters a prism with three free-form faces, is reflected at the far mirror and once more inside the
front face, and leaves through the third face. Behind it stand a low-pass filter with the field
stop and a small liquid crystal display.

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
  with c = 1/radius. The patent gives the shape in polar terms c4 to c25. The powers of x and y
  here were calculated from them.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.2), (0, -13.2), (17.5, 0), (17.5, 13.2),
  (17.5, -13.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35.2503319 | air | stop, reference plane, place of the eye, surface 0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -427.279 | 2.4139275 | 1.53 / 55 | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -65.463 | 17.2930537 | mirror | mirror inside the prism, surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -427.279 | 7.8747515 | mirror | mirror inside the prism, surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -98.094 | 2.1740998 | air | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.8 | 1.4917 / 57 | low-pass filter, field stop, surface 5 in the patent |
| 12 | sphere | infinity | 0.2 | air | surface 6 in the patent |
| 13 | sphere | infinity | 0.2 | 1.485 / 55 | polarizer, films and color filter of the display, taken as one block, surface 7 in the patent |
| 14 | sphere | infinity | 1.1 | 1.516 / 55 | surface 8 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^1 | 1.808544E-06 | -3.904094E-06 | 1.808544E-06 | -4.729219E-04 |
| x^2 y^0 | -0.00130039 | -0.0025921 | -0.00130039 | 0.00711592 |
| x^0 y^2 | -3.196147E-05 | -7.297879E-04 | -3.196147E-05 | -0.0263584 |
| x^2 y^1 | -8.466527E-06 | -2.084690E-05 | -8.466527E-06 | -0.00196524 |
| x^0 y^3 | -7.947230E-07 | 1.474413E-05 | -7.947230E-07 | 0.00160133 |
| x^4 y^0 | 2.086528E-08 | -8.255288E-07 | 2.086529E-08 | 1.931600E-05 |
| x^2 y^2 | -1.798209E-07 | -1.414423E-06 | -1.798209E-07 | 2.367120E-04 |
| x^0 y^4 | -2.140351E-08 | -4.464840E-07 | -2.140350E-08 | -6.828400E-05 |
| x^4 y^1 | 2.280950E-09 | 1.411770E-08 | 2.280950E-09 | -6.042500E-06 |
| x^2 y^3 | -5.805100E-09 | 2.141580E-08 | -5.805100E-09 | -5.103800E-06 |
| x^0 y^5 | 4.035500E-10 | 1.372530E-08 | 4.035500E-10 | 1.579340E-06 |
| x^6 y^0 | -3.841720E-12 | 4.190800E-10 | -3.853720E-12 |  |
| x^4 y^2 | -5.743800E-12 | 8.996400E-10 | -5.683800E-12 |  |
| x^2 y^4 | -1.650900E-11 | -2.493960E-09 | -1.644900E-11 |  |
| x^0 y^6 | -5.691720E-12 | -5.105200E-10 | -5.703720E-12 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -59.1800276 | 4.76 | 0 | 0 | decenter first |
| 4 | 0 | 55.1301244 | 20.77 | 0 | 0 | decenter first |
| 6 | 0 | -52.4033201 | -20.77 | 0 | 0 | decenter first |
| 8 | 0 | 74.5343575 | -56.99 | 0 | 0 | decenter first |
| 10 | 0 | 9.2533705 | 3.23 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge | height x on the display of the ray to its edge | ray at x = 3.5 mm in the reference plane, angle 17.5 degrees | 7.11 | mm | 0.06 | printed | text, Lx of the display and ray D |

## Printed but not compared

- Aberration curves: none in the text.

## Notes

- Check: rays were traced to the image for all fields with a pupil of 4 mm. They meet within 0.020
  to 0.051 mm (rms diameter).
- Focal length: not printed. Rays close to the axis give 34.4 mm in the plane of the drawing and
  36.0 mm across it.
- The patent writes the free-form faces with 25 terms in polar coordinates, numbered as in Code V.
  They were changed into powers of x and y without any loss. Their constant part was put into the
  place of the surface.
- The printed list of the terms jumps over c24, but the tables have it. It is the term (15 r⁶ - 20
  r⁴ + 6 r²) cos 2t of the usual list.
- The patent gives no size for the pupil. The rays of the check fill 4 mm at the reference plane.
- Letters in the numbers are damaged. c4 of the first row is printed as "-6342#-04" and in the
  third row, the same face, as "-6#342e-04"; -6.342e-04 is used. c5 is 3.331e-04 in the first row
  and -3.331e-04 in the third; the minus sign gives a sharp picture. c12 of the second face is
  printed as "-4.72Ce-08"; -4.720e-08 is used.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
