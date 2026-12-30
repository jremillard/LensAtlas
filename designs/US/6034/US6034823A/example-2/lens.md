# Eyepiece of a head-mounted display, freeform prism, 37 degrees wide, example 2

- lens: US6034823A/example-2
- source: US6034823A
- example: Example 2, in text.md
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
| 1 | sphere | infinity | 25.617 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -109.365 | 6.8867876 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.8944063 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -109.365 | 0.1287328 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2.2418058 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 9 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.010025 | 0.008951 |
| x^0 y^2 | -0.010133 | -0.016101 |
| x^2 y^1 | 2.541500E-05 | -7.645400E-05 |
| x^0 y^3 | 5.660800E-05 | -0.0023326 |
| x^4 y^0 | -1.383600E-06 | 2.049100E-05 |
| x^2 y^2 | -3.431500E-06 | -5.503500E-04 |
| x^0 y^4 | -2.148100E-06 | -1.849900E-04 |
| x^4 y^1 | 3.561500E-08 | 1.578200E-06 |
| x^2 y^3 | 6.670300E-08 | -3.615100E-05 |
| x^0 y^5 | -4.148300E-08 |  |
| x^6 y^0 | 2.648400E-10 |  |
| x^4 y^2 | -4.550100E-10 |  |
| x^2 y^4 | -1.250500E-08 |  |
| x^0 y^6 | 8.739700E-09 |  |
| x^6 y^1 | -1.187000E-10 |  |
| x^4 y^3 | -4.943900E-12 |  |
| x^2 y^5 | 4.625900E-10 |  |
| x^0 y^7 | -1.963100E-10 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.977 | -14.61 | 0 | 0 | decenter first |
| 4 | 0 | -12.8723362 | 33.89 | 0 | 0 | decenter first |
| 6 | 0 | 6.8453757 | -33.89 | 0 | 0 | decenter first |
| 8 | 0 | 11.9829969 | -78.93 | 0 | 0 | decenter first |
| 10 | 0 | -11.0044182 | 34.94 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The coefficient C_21 of surface 9 (x^4 y^1) was added after a second look at the text. The light
  is a little sharper with it.
- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.030 to 0.084 mm (rms diameter).
- The coefficients C_17 (-4.1483) and C_21 (3.5615) of the large mirror face have the power 10^-6
  in the text. With these the picture is blurred. With 10^-8, a digit easily misread as 6, all
  rays come together, so -8 is used for both.
- Focal length: not printed. It was calculated from rays close to the axis: 20.8 mm in the plane
  of the drawing (y) and 22.3 mm across it (x).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
