# Eyepiece for a display worn on the head, free-form prism, 30.3 degrees wide, example 1

- lens: US6310728B1/example-1
- source: US6310728B1
- example: Numerical Example 1, in text.md
- type: eyepiece for a head-mounted display, freeform prism
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 18.8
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.65), (0, -11.65), (15.13, 0), (15.13,
  11.65), (15.13, -11.65).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35.2703212 | air | stop, reference plane, place of the eye, surface 0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -422.096 | 2.1192058 | 1.57 / 33.8 | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -67.41 | 17.4443798 | mirror | mirror inside the prism, surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -422.096 | 7.3086739 | mirror | mirror inside the prism, surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -111.388 | 2.9676091 | air | surface 4 in the patent |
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
| x^0 y^1 | 5.547297E-07 | -1.598574E-06 | 5.547297E-07 | -3.431516E-04 |
| x^2 y^0 | -0.00117889 | -0.00265227 | -0.00117889 | 0.00363342 |
| x^0 y^2 | -1.102782E-04 | -6.772483E-04 | -1.102782E-04 | -0.0275991 |
| x^2 y^1 | -3.976086E-06 | -3.571684E-05 | -3.976086E-06 | -0.00150283 |
| x^0 y^3 | 2.161369E-07 | 1.510868E-05 | 2.161369E-07 | 0.00118842 |
| x^4 y^0 | 9.165697E-09 | -7.424771E-07 | 9.165607E-09 | 2.687600E-05 |
| x^2 y^2 | -1.247746E-07 | -1.396934E-06 | -1.247748E-07 | 1.794240E-04 |
| x^0 y^4 | -8.260663E-09 | -5.032727E-07 | -8.260753E-09 | -9.772000E-06 |
| x^4 y^1 | 1.184650E-09 | 4.677000E-09 | 1.184650E-09 | -4.141210E-06 |
| x^2 y^3 | -2.749300E-09 | 3.079400E-08 | -2.749300E-09 | -4.297580E-06 |
| x^0 y^5 | -6.195000E-11 | -1.655500E-08 | -6.195000E-11 | -1.874420E-07 |
| x^6 y^0 | -7.375020E-12 | 2.491100E-10 | -7.335020E-12 |  |
| x^4 y^2 | 6.626310E-11 | 4.285500E-10 | 6.674310E-11 |  |
| x^2 y^4 | -9.303690E-11 | -1.960950E-09 | -9.315690E-11 |  |
| x^0 y^6 | -1.267020E-12 | 8.528900E-10 | -1.187020E-12 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -59.4100265 | 4.71 | 0 | 0 | decenter first |
| 4 | 0 | 55.270328 | 20.58 | 0 | 0 | decenter first |
| 6 | 0 | -52.4880348 | -20.58 | 0 | 0 | decenter first |
| 8 | 0 | 73.673545 | -54.9 | 0 | 0 | decenter first |
| 10 | 0 | 9.1305398 | 1.19 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge | height x on the display of the ray to its edge | ray at x = 3.5 mm in the reference plane, angle 15.13 degrees | 6.1 | mm | 0.06 | printed | text, Lx of the display and ray D |

## Printed but not compared

- Aberration curves: none in the text.

## Notes

- Check: rays were traced to the image for all fields with a pupil of 4 mm. They meet within 0.020
  to 0.059 mm (rms diameter).
- Focal length: not printed. Rays close to the axis give 33.9 mm in the plane of the drawing and
  35.2 mm across it.
- The patent writes the free-form faces with 25 terms in polar coordinates, numbered as in Code V.
  They were changed into powers of x and y without any loss. Their constant part was put into the
  place of the surface.
- The printed list of the terms jumps over c24, but the tables have it. It is the term (15 r⁶ - 20
  r⁴ + 6 r²) cos 2t of the usual list.
- The patent gives no size for the pupil. The rays of the check fill 4 mm at the reference plane.
- The first and third row are the same face, but c22 is -5.169e-12 and -5.189e-12, and c25 is
  -2.187e-13 and -2.157e-13. The rays cannot tell them apart, so each row keeps its own number.
- c9 of the second face (the mirror) is printed as -7.984e-07. The patent tells where three rays
  meet the field stop and the edge of the display. With the minus sign the upper one misses both
  by 0.29 mm, with plus all three come within 0.06 mm. Of all changes of one digit or sign this
  one fits best, and example 2 has a plus there too. So plus is used.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
