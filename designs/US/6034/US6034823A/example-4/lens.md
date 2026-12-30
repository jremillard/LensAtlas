# Eyepiece of a head-mounted display, freeform prism, 37 degrees wide, example 4

- lens: US6034823A/example-4
- source: US6034823A
- example: Example 4, in text.md
- type: eyepiece for a head-mounted display, freeform prism
- elements: 1
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 22.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece by Olympus for a display worn on the head, traced from the eye to the small display. A
plastic prism has three faces. The face next to the eye lets the light in and later reflects it
inside. The far face is a freeform mirror, and the light leaves through the third face to the
display.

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.8), (0, -13.8), (18.5, 0), (18.5, 13.8),
  (18.5, -13.8).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.658 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -121.59 | 8.5019299 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.9769043 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -121.59 | -1.1891213 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 1.2381673 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | even asphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.707800E-06 | 9.162200E-09 | 1.404900E-11 | -3.103500E-14 |
| 7 | 0 | -4.707800E-06 | 9.162200E-09 | 1.404900E-11 | -3.103500E-14 |
| 11 | 0 | -4.707800E-06 | 9.162200E-09 | 1.404900E-11 | -3.103500E-14 |

| term | surface 5 | surface 9 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.0099228 | -0.018423 |
| x^0 y^2 | -0.0098116 | -0.047478 |
| x^2 y^1 | 4.546200E-05 | 5.160500E-04 |
| x^0 y^3 | 3.068100E-05 | -0.0052664 |
| x^4 y^0 | -4.631700E-06 | 4.748200E-04 |
| x^2 y^2 | -4.100800E-06 | -5.462200E-04 |
| x^0 y^4 | -3.834500E-06 | -2.444700E-04 |
| x^4 y^1 | -1.645400E-07 | -2.022400E-05 |
| x^2 y^3 | 1.659700E-07 | -1.235000E-04 |
| x^0 y^5 | 2.162500E-07 |  |
| x^6 y^0 | 8.651900E-09 | -2.440300E-06 |
| x^4 y^2 | 3.450100E-09 | 3.517200E-07 |
| x^2 y^4 | 4.025000E-09 | -1.189500E-05 |
| x^0 y^6 | 1.075100E-08 |  |
| x^6 y^1 | 2.723100E-10 | 2.371600E-07 |
| x^4 y^3 | -5.596200E-10 | -1.160500E-08 |
| x^2 y^5 | -1.013900E-09 | -3.898800E-07 |
| x^0 y^7 | -5.380500E-10 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.771 | -15 | 0 | 0 | decenter first |
| 4 | 0 | -9.2372117 | 29.93 | 0 | 0 | decenter first |
| 6 | 0 | 3.7633304 | -29.93 | 0 | 0 | decenter first |
| 8 | 0 | 11.9944689 | -83.38 | 0 | 0 | decenter first |
| 10 | 0 | -11.9945099 | 39.19 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.025 to 0.072 mm (rms diameter).
- Focal length: not printed. It was calculated from rays close to the axis: 20.8 mm in the plane
  of the drawing (y) and 19.6 mm across it (x).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
