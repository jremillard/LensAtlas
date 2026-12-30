# Eyepiece for a head-worn display with freeform prisms, 25.98 mm

- lens: US6795042B1/example-18
- source: US6795042B1
- example: Example 18, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 25.98
- half_field_deg: 12.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. Two plastic prisms with free curved faces: the one in
front of the eye is the magnifier, the other one, in the middle of the face, sends the light of
one display to both eyes. The table runs backwards, from the eye to the display. By Olympus, from
the patent "Image display apparatus".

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

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.5), (0, -7.5), (10, 0), (10, 7.5), (10,
  -7.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 36 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -99.17 | 8.4448454 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -14.2375503 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -99.17 | 4.8560644 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2.2141821 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -18.6379331 | 1.5254 / 56.2 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 16.2412375 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -6.77 | air | surface 8 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -5.134400E-06 | 5.456000E-09 |
| 7 | 0 | -5.134400E-06 | 5.456000E-09 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.013402 | -0.019489 | -0.086443 | 0.019984 | -0.010029 |
| x^0 y^2 | -0.011018 | -0.0038808 | -0.03946 | 0.017719 | 0.0046836 |
| x^2 y^1 | 2.982800E-06 | 0.0048522 | 0.0080248 | 2.272000E-04 |  |
| x^0 y^3 | -4.682900E-06 | 0.0048858 | 0.009164 | 2.234500E-04 |  |
| x^4 y^0 | -2.407900E-06 | 1.857500E-04 | -6.231800E-05 | 6.140700E-06 |  |
| x^2 y^2 | -3.111500E-06 | -7.730000E-04 | 0.0014493 | 2.341200E-05 |  |
| x^0 y^4 | -2.250500E-06 | -6.029100E-04 | 0.0016706 | -1.491600E-06 |  |
| x^4 y^1 | 1.045200E-07 |  |  |  |  |
| x^2 y^3 | 1.108400E-07 |  |  |  |  |
| x^0 y^5 | 2.683300E-08 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 12.74 | -2.52 | 0 | 0 | decenter first |
| 4 | 0 | -13.4943539 | 31.39 | 0 | 0 | decenter first |
| 6 | 0 | 7.1207558 | -31.39 | 0 | 0 | decenter first |
| 8 | 0 | 7.7639963 | -72.08 | 0 | 0 | decenter first |
| 10 | 0 | -0.8837408 | -172.02 | 0 | 0 | decenter first |
| 12 | 0 | 2.967617 | 30.92 | 0 | 0 | decenter first |
| 14 | 0 | -3.6171543 | -144.3 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (10, 0) | 4.45 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 7.5) | 3.35 | mm | 0.27 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.004 to
  0.036 mm (rms diameter).
- Focal length: the patent prints none for this example. 25.98 mm was traced with a ray close to
  the axial ray (in y it is 24.06 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
