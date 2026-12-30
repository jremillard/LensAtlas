# Folded camera lens with a bendable mirror, 3.8 mm, F/2.2, focus at infinity

- lens: US6618209B2/example-b-far
- source: US6618209B2
- example: Example B, focus at infinity, in text.md
- type: camera lens, folded
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.2
- half_field_deg: 31.3
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus, from the patent "Optical apparatus". The light is folded in a
plastic prism with free curved faces. A bendable mirror behind the prism changes its shape to
focus, no lens moves. This is the state "focus at infinity" of Example B. The other states have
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
- Stop: surface 6.
- Entrance pupil diameter 1.727.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, -20), (26, 0), (26, 20), (26, -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.5168 / 64.1 | surface 1 in the patent |
| 2 | sphere | 10 | 2.73 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 2.1536265 | 1.5254 / 56.2 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -3.422331 | mirror | stop, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 2.0340422 | mirror | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 0.5462192 | air | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -0.6616214 | mirror | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -3.2232667 | 1.5254 / 56.2 | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -0.4642723 | air | surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | -17 | -0.8000512 | 1.808 / 40.6 | surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | -2.0003951 | air | surface 11 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 | surface 16 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.04702 | -0.035411 | -0.04702 | -0.063691 | -0.032044 | -0.063691 | -0.04702 |
| x^0 y^2 | -0.018559 | -0.022443 | -0.018559 | -0.052302 | -0.034056 | -0.052302 | -0.018559 |
| x^2 y^1 | -0.0021989 | -4.539600E-04 | -0.0021989 | 0.0020046 | -0.0011269 | 0.0020046 | -0.0021989 |
| x^0 y^3 | -0.0013752 | -6.651700E-04 | -0.0013752 | -0.0014613 | 9.323400E-04 | -0.0014613 | -0.0013752 |
| x^4 y^0 | 6.301100E-04 | 4.489100E-04 | 6.301100E-04 | -5.978800E-04 | -8.279300E-05 | -5.978800E-04 | 6.301100E-04 |
| x^2 y^2 | -2.353800E-04 | 2.229700E-04 | -2.353800E-04 | 2.544900E-04 | -9.559800E-04 | 2.544900E-04 | -2.353800E-04 |
| x^0 y^4 | -1.287200E-04 | -9.902700E-05 | -1.287200E-04 | 1.521200E-04 | -4.039100E-04 | 1.521200E-04 | -1.287200E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.37 | -12.78 | 0 | 0 | decenter first |
| 5 | 0 | 3.3465046 | -26.55 | 0 | 0 | decenter first |
| 7 | 0 | -2.0309727 | 26.55 | 0 | 0 | decenter first |
| 9 | 0 | -3.1479315 | 26.45 | 0 | 0 | decenter first |
| 11 | 0 | -0.6801798 | 10.56 | 0 | 0 | decenter first |
| 13 | 0 | 0.568557 | -10.56 | 0 | 0 | decenter first |
| 15 | 0 | 1.9124204 | -26.45 | 0 | 0 | decenter first |
| 17 | 0 | -3.7194423 | 11.76 | 0 | 0 | decenter first |
| 19 | 0 | 0.0042427 | 0 | 0 | 0 | decenter first |
| 21 | 0 | -0.0043908 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26, 0) | 1.82 | mm | 0.15 | printed | text, size of the image |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- Condition values for the shape of the mirrors.

## Notes

- Example D uses the same prism. Three coefficients differ between the two tables: C8 of free-form
  surface 1 (-2.1989e-2 here, -2.1989e-3 in Example D), C11 of free-form surface 1 (-6.3011e-4
  here, +6.3011e-4 in Example D) and C13 of free-form surface 3 (-2.5449e-4 here, +2.5449e-4 in
  Example D). With the numbers of Example D the picture is sharp here too, with those of Example B
  it is not (spots of 0.4 to 1 mm). So the numbers of Example D are used.
- The text gives a focal length of 3.8 mm. Traced with rays close to the axial ray it is 4.43 mm
  in x and 4.06 mm in y. The tilted mirrors and faces do not act the same in both directions.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.039 to
  0.135 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
