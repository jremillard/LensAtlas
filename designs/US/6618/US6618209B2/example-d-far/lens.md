# Folded camera lens with a bendable mirror, 4.2 mm, F/2.8, focus at infinity

- lens: US6618209B2/example-d-far
- source: US6618209B2
- example: Example D, focus at infinity, in text.md
- type: camera lens, folded
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus, from the patent "Optical apparatus". The light is folded in a
plastic prism with free curved faces. A bendable mirror behind the prism changes its shape to
focus, no lens moves. This is the state "focus at infinity" of Example D. The other states have
folders of their own, because the shape of the mirrors is different.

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
- Stop: surface 7.
- Entrance pupil diameter 1.5.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.2), (0, -20.2), (26.1, 0), (26.1, 20.2),
  (26.1, -20.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.5168 / 64.1 | surface 1 in the patent |
| 2 | sphere | 10 | 3.7 | air | surface 2 in the patent |
| 3 | sphere | infinity | -0.97 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 2.1536265 | 1.5254 / 56.2 | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -3.422331 | mirror | stop, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2.0340422 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0.5462192 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -0.6616214 | mirror | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -3.2232667 | 1.5254 / 56.2 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -1.0591606 | air | surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | -0.5500909 | 1.5163 / 64.1 | surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | -2.0003951 | air | surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.047148 | -0.035411 | -0.047148 | -0.063691 | -0.032044 | -0.063691 | -0.047148 |
| x^0 y^2 | -0.018559 | -0.022443 | -0.018559 | -0.052302 | -0.034056 | -0.052302 | -0.018559 |
| x^2 y^1 | -0.0021989 | -4.539600E-04 | -0.0021989 | 0.0020046 | -0.0011269 | 0.0020046 | -0.0021989 |
| x^0 y^3 | -0.0013752 | -6.651700E-04 | -0.0013752 | -0.0014613 | 9.323400E-04 | -0.0014613 | -0.0013752 |
| x^4 y^0 | 6.301100E-04 | 4.489100E-04 | 6.301100E-04 | -5.978800E-04 | -8.279300E-05 | -5.978800E-04 | 6.301100E-04 |
| x^2 y^2 | -2.353800E-04 | 2.229700E-04 | -2.353800E-04 | 2.544900E-04 | -9.559800E-04 | 2.544900E-04 | -2.353800E-04 |
| x^0 y^4 | -1.287200E-04 | -9.902700E-05 | -1.287200E-04 | 1.521200E-04 | -4.039100E-04 | 1.521200E-04 | -1.287200E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -3.37 | -12.78 | 0 | 0 | decenter first |
| 6 | 0 | 3.3465046 | -26.55 | 0 | 0 | decenter first |
| 8 | 0 | -2.0309727 | 26.55 | 0 | 0 | decenter first |
| 10 | 0 | -3.1479315 | 26.45 | 0 | 0 | decenter first |
| 12 | 0 | -0.6801798 | 10.56 | 0 | 0 | decenter first |
| 14 | 0 | 0.568557 | -10.56 | 0 | 0 | decenter first |
| 16 | 0 | 1.9124204 | -26.45 | 0 | 0 | decenter first |
| 18 | 0 | -3.5845054 | 11.76 | 0 | 0 | decenter first |
| 20 | 0 | -0.0002076 | 0 | 0 | 0 | decenter first |
| 22 | 0 | -0.0043908 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.1, 0) | 2.05 | mm | 0.16 | printed | text, size of the image |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- Condition values for the shape of the mirrors.

## Notes

- The text gives a focal length of 4.2 mm. Traced with rays close to the axial ray it is 5.05 mm
  in x and 4.60 mm in y. The tilted mirrors and faces do not act the same in both directions.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.033 to
  0.130 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
