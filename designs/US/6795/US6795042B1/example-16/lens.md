# Eyepiece for a head-worn display with freeform prisms, 25.77 mm

- lens: US6795042B1/example-16
- source: US6795042B1
- example: Example 16, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 25.77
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
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32.73 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -61 | 6.707725 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -10.8921359 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -61 | 4.2022748 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 9.8145671 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -25.2087687 | 1.5254 / 56.2 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 22.2419101 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 22.3111564 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 4.12 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -2.848500E-06 | 8.907000E-09 |
| 7 | 0 | -2.848500E-06 | 8.907000E-09 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.012212 | 0.01033 | -0.008536 | 0.008536 | 0.012329 |
| x^0 y^2 | -0.012499 | -0.022053 | -0.0088071 | 0.0088071 | 0.0067124 |
| x^2 y^1 | -7.211500E-06 | -8.524300E-05 | 7.180100E-05 | -7.180100E-05 | -3.950100E-05 |
| x^0 y^3 | 3.689300E-05 | -0.0013497 | 7.608600E-05 | -7.608600E-05 | -1.380900E-04 |
| x^4 y^0 | -2.859300E-06 | 1.114800E-04 | 6.321300E-07 | -6.321300E-07 | -1.662800E-06 |
| x^2 y^2 | -3.007300E-06 | -2.604000E-04 | 8.233300E-06 | -8.233300E-06 | 3.630200E-06 |
| x^0 y^4 | -3.446200E-06 | 3.923000E-04 | 1.945500E-06 | -1.945500E-06 | -3.883200E-06 |
| x^4 y^1 | -1.634400E-09 |  |  |  |  |
| x^2 y^3 | -4.136400E-08 |  |  |  |  |
| x^0 y^5 | -2.034500E-08 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 9.84 | 0.88 | 0 | 0 | decenter first |
| 4 | 0 | -10.218186 | 29.73 | 0 | 0 | decenter first |
| 6 | 0 | 5.5467355 | -29.73 | 0 | 0 | decenter first |
| 8 | 0 | 6.3952941 | -36.4 | 0 | 0 | decenter first |
| 10 | 0 | -3.049635 | 127.23 | 0 | 0 | decenter first |
| 12 | 0 | -0.7525824 | -3.42 | 0 | 0 | decenter first |
| 14 | 0 | 8.1098974 | 134.92 | 0 | 0 | decenter first |
| 16 | 0 | 8.0892953 | -43.21 | 0 | 0 | decenter first |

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
- Check: rays through the stop were traced to the image for all fields. They meet within 0.001 to
  0.011 mm (rms diameter).
- Focal length: the patent prints none for this example. 25.77 mm was traced with a ray close to
  the axial ray (in y it is 20.84 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
