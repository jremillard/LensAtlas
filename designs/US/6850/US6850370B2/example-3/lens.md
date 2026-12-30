# Folded camera lens, one prism with four freeform mirrors, 3.24 mm, 52.6 x 40.6 degrees

- lens: US6850370B2/example-3
- source: US6850370B2
- example: Example 3, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 3.24
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block of plastic with a curved face where the light goes in, four curved
mirrors inside and a curved face where it goes out. The mirrors are tilted and have no axis of
symmetry, only a plane. The path of the light crosses itself in two triangles, which makes the
lens very small. There is a picture in the middle of the path. By Olympus, from the patent "Image-
forming optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles. The shifts, tilts and
  distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 1.15.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.3), (0, -20.3), (26.3, 0), (26.3, 20.3),
  (26.3, -20.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.1 | air | stop, surface 1 in the patent |
| 2 | sphere | infinity | 0 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 6.18 | 1.4924 / 57.6 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -4.2393 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 11.5741933 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | -4.0261619 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 4.1159798 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0 | air | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 2.03 | air | surface 9 in the patent |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.085814 | -0.040084 | 0.010574 | -0.028107 | 0.028668 | 0.004592 |
| x^0 y^2 | 0.0097753 | -0.014944 | 0.037396 | -0.021096 | 0.033258 | 0.0034434 |
| x^2 y^1 | 0.0049999 | 0.0019913 | 0.0062001 | 3.330900E-04 | -6.365600E-04 | -0.024885 |
| x^0 y^3 |  | -7.024800E-06 | 6.087300E-04 | 0.0012654 | -4.330400E-04 |  |
| x^4 y^0 |  | 6.267000E-04 | 4.691000E-04 | 1.318200E-04 | 1.798100E-05 |  |
| x^2 y^2 | -5.761700E-04 | -1.928300E-04 | -9.819300E-04 | 5.224900E-04 | 4.117000E-04 | 0.0078349 |
| x^0 y^4 |  | -9.532000E-05 | -2.900800E-04 | 1.821300E-04 | 1.147400E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -2.31 | 0 | 0 | decenter first |
| 5 | 0 | -0.17 | -25.2 | 0 | 0 | decenter first |
| 7 | 0 | -2.1274716 | -45.77 | 0 | 0 | decenter first |
| 9 | 0 | 4.012549 | -0.020442 | 0 | 0 | decenter first |
| 11 | 0 | 1.3890357 | 49.43 | 0 | 0 | decenter first |
| 13 | 0 | -2.4032708 | 31.67 | 0 | 0 | decenter first |
| 15 | 0 | 0 | -2 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.03 | printed | the table |
| height_x | image height in x | (26.3, 0) | 1.6 | mm | 0.06 | printed | text, image height and field angle of all examples |
| height_y | image height in y, mean of the two sides | (0, 20.3) and (0, -20.3) | 1.2 | mm | 0.05 | printed | text, image height and field angle of all examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent says that all places count from surface 2. They do not: the middle ray then misses
  the mirrors. Surfaces 4 and 5 count from the tilted axes of surface 3, and surfaces 6 to 9 from
  axes along the ray that leaves mirror 5. With this the middle ray meets every printed point
  within 0.03 mm.
- The patent does not print where on that ray the axes for surfaces 6 to 9 begin. 3.79 mm behind
  mirror 5 gives the sharpest picture, and a picture of nearly the printed size. This is the only
  number here that is not printed.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.021 mm (rms diameter).
- The text prints one focal length for all examples, 3.24 mm. Traced close to the middle ray it is
  3.16 mm in x and 3.21 mm in y.
- The patent prints the distance of the object as -1000, counted against the light. It is read as
  an object 1 m in front of the lens.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
