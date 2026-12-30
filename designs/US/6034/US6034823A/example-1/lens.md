# Eyepiece of a head-mounted display, freeform prism, 37 degrees wide, example 1

- lens: US6034823A/example-1
- source: US6034823A
- example: Example 1, in text.md
- type: eyepiece for a head-mounted display, freeform prism
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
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
| 1 | sphere | infinity | 25.777 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -167.559 | 10.3462982 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.9904382 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -167.559 | 8.3632463 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 3.932317 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 9 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.0089985 | -0.0092271 |
| x^0 y^2 | -0.0082644 | -0.024569 |
| x^2 y^1 | 1.372700E-05 | 9.065600E-04 |
| x^0 y^3 | 3.785200E-05 | 0.0018803 |
| x^4 y^0 | -7.636900E-07 | 8.673900E-06 |
| x^2 y^2 | -3.251100E-06 | 1.814400E-04 |
| x^0 y^4 | 3.475300E-08 | 5.330300E-05 |
| x^4 y^1 | 2.939900E-08 | -9.322100E-07 |
| x^2 y^3 | -6.217200E-08 | -1.646600E-05 |
| x^0 y^5 | 1.576700E-07 | -1.135100E-05 |
| x^6 y^0 | -9.293200E-10 |  |
| x^4 y^2 | 1.753200E-09 |  |
| x^2 y^4 | 4.055000E-09 |  |
| x^0 y^6 | 5.829300E-09 |  |
| x^6 y^1 | -1.198700E-10 |  |
| x^4 y^3 | 2.200200E-10 |  |
| x^2 y^5 | 4.271000E-10 |  |
| x^0 y^7 | 7.994800E-11 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.108 | -19.22 | 0 | 0 | decenter first |
| 4 | 0 | -6.0978476 | 27.28 | 0 | 0 | decenter first |
| 6 | 0 | 0.6775129 | -27.28 | 0 | 0 | decenter first |
| 8 | 0 | 10.2342945 | -67.68 | 0 | 0 | decenter first |
| 10 | 0 | -2.6362026 | 25.26 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.027 to 0.072 mm (rms diameter).
- The coefficient C_14 of the last face reads 1.8144 x 10^-1 in the text. This would ruin the
  picture. With 10^-4, the power its neighbors have, all rays come together, so -4 is used.
- Focal length: not printed. It was calculated from rays close to the axis: 20.5 mm in the plane
  of the drawing (y) and 22.3 mm across it (x).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
