# Folded zoom lens with 11 mirrors in three blocks, 2.0x

- lens: US6636360B1/embodiment-14
- source: US6636360B1
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 8.82
- half_field_deg: 31.3
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens from three blocks of glass or plastic with curved mirrors (four, four and three of
them) and flat faces where the light goes in and out. The light is thrown to and fro inside the
blocks. The second and the third block move along one direction to zoom. The mirrors are tilted
and have no axis of symmetry, only a plane. By Canon, from the patent "Reflecting type of zoom
optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle in the plane of the drawing, all
  from the middle of the stop. The angle turns counterclockwise, from z towards +y. The shifts,
  tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent gives a surface as z = A/B + the sum of C_mn, with C_02 for y²,
  C_21 for x²y and so on (the first number is the power of x, the second that of y).
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 33, plane.

| position | d12 | d23 | d32 | entrance pupil diameter | half field (deg) | half field x (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 5.56 | 15.97 | -11.91 | 2 | 31.3 | 26.0 | 20 |
| 2 | 14.76 | 10.87 | -16.01 | 2.5 | 24.6 | 20.1 | 15.3 |
| 3 | 30.43 | 5.31 | -26.12 | 3.0 | 16.9 | 13.7 | 10.3 |

Position 1 is the wide end, 3 the telephoto end. The half field is that of the corner, with the angles in x and y after it.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air | stop, surface 1 in the patent |
| 2 | sphere | infinity | 5 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -7.8935222 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 7.83 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | -5 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 4.414738 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | d12 | air | surface 7 in the patent |
| 13 | sphere | infinity | 5 | 1.51633 / 64.15 | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -7.8935222 | mirror | mirror inside the prism, surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 7.83 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | -5 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 4.414738 | mirror | mirror inside the prism, surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | d23 | air | surface 13 in the patent |
| 24 | sphere | infinity | 7 | 1.51633 / 64.15 | surface 14 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | -11.053748 | mirror | mirror inside the prism, surface 15 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity | 7 | mirror | mirror inside the prism, surface 16 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | infinity | -6.1806332 | mirror | mirror inside the prism, surface 17 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | sphere | infinity | d32 | air | surface 18 in the patent |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 10 | surface 15 | surface 21 | surface 26 | surface 30 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0334111 | 0.0102387 | -0.00607848 | 0.00244694 | -0.00613092 | -0.0185311 |
| x^0 y^2 | -0.0187643 | 0.0103027 | -0.00736823 | 0.0157404 | -0.00752914 | -0.00743703 |
| x^2 y^1 | -3.380350E-04 | 1.510640E-04 | -6.775520E-05 | 5.126550E-04 | -7.041070E-04 | 3.375470E-05 |
| x^0 y^3 | 1.429690E-05 | 1.150210E-04 | -9.762470E-05 | -7.664580E-06 | 2.444690E-05 | 1.194220E-05 |
| x^4 y^0 | -2.857150E-05 | 1.186550E-06 | -1.608950E-07 | 1.175380E-06 | 9.996960E-05 | 1.364010E-06 |
| x^2 y^2 | -1.704820E-05 | 1.488070E-05 | -1.340430E-07 | 2.537730E-06 | 4.271840E-05 | -7.409200E-06 |
| x^0 y^4 | -1.496330E-05 | 8.039840E-07 | -1.940290E-07 | 4.467110E-06 | 4.295940E-06 | 1.540820E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -28 | 0 | 0 | decenter first |
| 5 | 0 | -4.1952838 | 28 | 0 | 0 | decenter first |
| 7 | 0 | -11.61 | 0 | 0 | 0 | decenter first |
| 9 | 0 | -7.41 | -28 | 0 | 0 | decenter first |
| 11 | 0 | -2.3473578 | 28 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 28 | 0 | 0 | decenter first |
| 16 | 0 | 4.1952838 | -28 | 0 | 0 | decenter first |
| 18 | 0 | 11.61 | 0 | 0 | 0 | decenter first |
| 20 | 0 | 7.41 | 28 | 0 | 0 | decenter first |
| 22 | 0 | 2.3473578 | -28 | 0 | 0 | decenter first |
| 25 | 0 | 0 | 28 | 0 | 0 | decenter first |
| 27 | 0 | 5.8786951 | -28 | 0 | 0 | decenter first |
| 29 | 0 | 10.38 | -28 | 0 | 0 | decenter first |
| 31 | 0 | 3.2863009 | 28 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y | image height in y, mean of the two sides | position 1, (0, 20) and (0, -20) | 3.0 | mm | 0.17 | printed | data of the embodiment, image size |
| height_x | image height in x | position 1, (26, 0) | 4.0 | mm | 0.2 | printed | data of the embodiment, image size |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.161,
  0.151, 0.152 mm or better (rms diameter) at the three positions.
- Focal length: the patent prints none for it. 8.82 mm was traced with a ray close to the middle
  ray at the wide end (in y it is 9.19 mm); at the telephoto end it is 16.60 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
