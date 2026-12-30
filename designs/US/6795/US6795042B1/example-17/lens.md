# Eyepiece for a head-worn display with freeform prisms, 26.16 mm

- lens: US6795042B1/example-17
- source: US6795042B1
- example: Example 17, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 26.16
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
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 39.11 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -95.45 | 7.1684878 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.5525151 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -95.45 | 6.2354059 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 15.846308 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -5.1645674 | 1.5254 / 56.2 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 5.1421598 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 18.6298215 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -6.574000E-08 | 1.384900E-09 |
| 7 | 0 | -6.574000E-08 | 1.384900E-09 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.010306 | -0.0075538 | -0.076923 | -0.011587 | -0.076923 |
| x^0 y^2 | -0.010412 | 6.269600E-04 | -0.0093217 | 0.011772 | -0.0093217 |
| x^2 y^1 | 2.009600E-05 | 0.0013858 | 0.003876 | 0.0010849 | 0.003876 |
| x^0 y^3 | 2.878700E-05 | 0.0020287 | -9.473600E-04 | -1.820600E-04 | -9.473600E-04 |
| x^4 y^0 | -7.796700E-07 | 8.030300E-05 | -7.284400E-04 | -5.465100E-04 | -7.284400E-04 |
| x^2 y^2 | -2.399600E-06 | -1.535000E-04 | 6.567500E-04 | 1.719500E-04 | 6.567500E-04 |
| x^0 y^4 | -2.620800E-06 | -6.507000E-05 | -4.935900E-05 | -1.320200E-05 | -4.935900E-05 |
| x^4 y^1 | -6.010800E-08 |  |  |  |  |
| x^2 y^3 | 1.190700E-08 |  |  |  |  |
| x^0 y^5 | 1.487600E-08 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 9.05 | -10.7 | 0 | 0 | decenter first |
| 4 | 0 | -10.3203916 | 32.05 | 0 | 0 | decenter first |
| 6 | 0 | 4.9433891 | -32.05 | 0 | 0 | decenter first |
| 8 | 0 | 8.9784026 | -82.28 | 0 | 0 | decenter first |
| 10 | 0 | -15.2944899 | -121.08 | 0 | 0 | decenter first |
| 12 | 0 | -0.8902494 | 1.35 | 0 | 0 | decenter first |
| 14 | 0 | 1.0116783 | -1.35 | 0 | 0 | decenter first |
| 16 | 0 | -8.1885684 | -145.94 | 0 | 0 | decenter first |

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
- Check: rays through the stop were traced to the image for all fields. They meet within 0.025 to
  0.094 mm (rms diameter).
- Focal length: the patent prints none for this example. 26.16 mm was traced with a ray close to
  the axial ray (in y it is 23.43 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
