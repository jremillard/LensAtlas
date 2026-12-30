# Eyepiece for a head-worn display with freeform prisms, 29.07 mm

- lens: US6795042B1/example-28
- source: US6795042B1
- example: Example 28, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 29.07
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
| 1 | sphere | infinity | 30 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 36.05 | 1.5254 / 56.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -34.1805637 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 41.5939299 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0.9735456 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 21.5893519 | 1.5254 / 56.2 | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -24.3491436 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 25.4831335 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 4.99 | air | surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.008404 | -0.0048109 | 8.550400E-04 | -0.0041338 | 0.018948 | -0.0029136 | 0.010066 |
| x^0 y^2 | -0.0085943 | -0.0034151 | 0.0020899 | 0.0046863 | 0.0078112 | -0.0026792 | 0.010913 |
| x^2 y^1 |  | 7.698300E-06 | 3.971000E-06 |  |  |  |  |
| x^0 y^3 |  | 5.964300E-06 | 1.242700E-05 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.73 | -18.69 | 0 | 0 | decenter first |
| 5 | 0 | -15.4411904 | -28.27 | 0 | 0 | decenter first |
| 7 | 0 | 11.9557975 | -23.89 | 0 | 0 | decenter first |
| 9 | 0 | -0.2123887 | -1.33 | 0 | 0 | decenter first |
| 11 | 0 | -3.3119607 | 25.8 | 0 | 0 | decenter first |
| 13 | 0 | 7.4899402 | 28.93 | 0 | 0 | decenter first |
| 15 | 0 | -4.4673039 | 17.45 | 0 | 0 | decenter first |
| 17 | 0 | -0.02 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.13 | printed | place of the image in the table |
| height_x | image height in x | (10, 0) | 4.45 | mm | 0.68 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 7.5) | 3.35 | mm | 0.46 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.055 to
  0.108 mm (rms diameter).
- Focal length: the patent prints none for this example. 29.07 mm was traced with a ray close to
  the axial ray (in y it is 28.86 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
