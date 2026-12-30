# Viewer with a curved mirror and a freeform prism, 22.87 mm

- lens: US6757107B2/example-2
- source: US6757107B2
- example: Example 2, in text.md
- type: eyepiece, mirrors and lenses
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 22.87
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
- Entrance pupil diameter 15.
- Fields, field angle in deg as (x, y): (0, 0), (0, 3), (0, -3), (4, 0), (4, 3), (4, -3), (-4, 0),
  (-4, 3), (-4, -3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 400 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -68.1865295 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -8.443611 | 1.5254 / 56.2 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 10.1630361 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -20.6676725 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -1.1329116 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0042165 | 0.024678 | -0.016897 | -0.019611 | 0.012576 |
| x^1 y^1 |  |  | 0.036295 | 0.0087409 |  |
| x^0 y^2 | -0.0034107 | -0.017395 | -0.014614 | -0.018702 | 0.11918 |
| x^3 y^0 |  |  | 0.0010517 | 6.629900E-06 |  |
| x^2 y^1 | 3.625600E-06 | -0.0033803 | -0.0017559 | -6.409100E-04 | 0.0096789 |
| x^1 y^2 |  |  | 7.472500E-04 | 1.206700E-04 |  |
| x^0 y^3 | 8.482000E-06 | 3.917300E-04 | -0.0012463 | -3.745700E-04 | -0.013262 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | -32 | 0 | -22.5 | 0 | 0 | decenter first |
| 4 | 0 | -29.6750213 | 25.45 | 0 | 0 | decenter first |
| 6 | -9.69 | -5.7822084 | -57.93 | 9.31 | 0 | decenter first |
| 8 | -3.0543696 | 4.5166497 | -42.1937228 | -24.8748678 | -6.554237 | decenter first |
| 10 | 4.967092 | -6.1086259 | -21.5990357 | 16.6591153 | 6.4752391 | decenter first |
| 12 | 0 | 0.0625409 | -4.57 | 0 | 0 | decenter first |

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
- Check: rays through the stop were traced to the image for all fields. They meet within 0.313 to
  0.488 mm (rms diameter).
- Focal length: the patent prints none for this example. 22.87 mm was traced with a ray close to
  the axial ray (in y it is 27.32 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
