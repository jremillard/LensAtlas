# Viewer with a curved mirror and a freeform prism, 29.49 mm

- lens: US6757107B2/example-1
- source: US6757107B2
- example: Example 1, in text.md
- type: eyepiece, mirrors and lenses
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 29.49
- half_field_deg: 5.0
- wavelength_um: 0.58756
- reading: AI

## Description

A viewer that is looked into from a distance. A curved mirror 400 mm in front of the eye makes the
picture of one small prism with free curved faces; each eye has its own path, 20 to 64 mm apart.
The file has the path of one eye. The table runs backwards, from the eye to the display.  By
Olympus, from the patent "Optical path splitting element and image display apparatus using the
same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 12.
- Fields, field angle in deg as (x, y): (0, 0), (0, 3), (0, -3), (4, 0), (4, 3), (4, -3), (-4, 0),
  (-4, 3), (-4, -3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 400 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -64.7038963 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.1275486 | 1.5254 / 56.2 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 8.5614984 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -17.4734909 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -2.0473301 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0043277 | 0.035167 | -0.0018901 | -0.019553 | 0.033092 |
| x^1 y^1 |  |  | 0.017416 |  |  |
| x^0 y^2 | -0.0031324 | -0.059257 | -0.055547 | -0.030093 | 0.074345 |
| x^3 y^0 |  |  | 3.140800E-04 |  |  |
| x^2 y^1 | 6.533400E-06 | -0.0045764 | -0.0027604 | -2.499500E-04 | -0.0029928 |
| x^1 y^2 |  |  | -0.0026486 |  |  |
| x^0 y^3 | 5.777700E-06 | -1.274300E-04 | 0.0013332 | -2.794500E-04 | 0.0030439 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | -10 | 0 | -22.5 | 0 | 0 | decenter first |
| 4 | 0 | -26.8854217 | 4.77 | 0 | 0 | decenter first |
| 6 | -2.95 | -3.9126162 | -54.04 | 0.51 | 0 | decenter first |
| 8 | 2.8739074 | 6.3383358 | -48.6611257 | -0.3368657 | -0.382914 | decenter first |
| 10 | 0 | -4.0010893 | -10.91 | 0 | 0 | decenter first |
| 12 | 0 | -0.1167886 | 11.34 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.077 to
  0.293 mm (rms diameter).
- Focal length: the patent prints none for this example. 29.49 mm was traced with a ray close to
  the axial ray (in y it is 26.36 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
