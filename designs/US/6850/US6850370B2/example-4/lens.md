# Folded camera lens, one prism with four freeform mirrors, 3.24 mm, 52.6 x 40.6 degrees

- lens: US6850370B2/example-4
- source: US6850370B2
- example: Example 4, in text.md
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
| 4 | XY polynomial | infinity | 5.03 | 1.4924 / 57.6 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -3.5479549 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 11.9702048 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | -4.1940671 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 4.7210244 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0 | air | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 2.84 | air | surface 9 in the patent |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.050413 | -0.040862 | 0.012784 | -0.016942 | 0.037553 | 0.088112 |
| x^0 y^2 | -0.037336 | -0.038025 | 0.036059 | -0.027882 | 0.02024 | 0.12154 |
| x^2 y^1 | 0.049418 | 1.553000E-04 | 0.0077983 | -0.0018823 | -9.755500E-04 | -0.075941 |
| x^0 y^3 | -0.014142 | -0.0013834 | 0.0029294 | 4.583900E-04 | 0.0017498 | -0.0058052 |
| x^4 y^0 | 0.013334 | 3.235800E-04 |  | 1.703600E-04 | 5.491900E-05 | 0.0096458 |
| x^2 y^2 | 0.023396 | -2.499700E-04 |  | 5.505300E-05 | -4.553600E-05 | -0.0027619 |
| x^0 y^4 | -1.858900E-04 | -1.595500E-04 |  | 4.162100E-05 | 1.252200E-04 | 0.014379 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 15.02 | 0 | 0 | decenter first |
| 5 | 0 | 0.89 | -32.5 | 0 | 0 | decenter first |
| 7 | 0 | -1.4746239 | -45 | 0 | 0 | decenter first |
| 9 | 0 | 4.9413255 | -44.9309373 | 0 | 0 | decenter first |
| 11 | 0 | -1.7372395 | -45 | 0 | 0 | decenter first |
| 13 | 0 | 1.9555123 | -34.59 | 0 | 0 | decenter first |
| 15 | 0 | 0 | 18.22 | 0 | 0 | decenter first |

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
- The patent does not print where on that ray the axes for surfaces 6 to 9 begin. 2.06 mm behind
  mirror 5 gives the sharpest picture, and a picture of nearly the printed size. This is the only
  number here that is not printed.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.003 to
  0.044 mm (rms diameter).
- The text prints one focal length for all examples, 3.24 mm. Traced close to the middle ray it is
  3.27 mm in x and 3.25 mm in y.
- The patent prints the distance of the object as -1000, counted against the light. It is read as
  an object 1 m in front of the lens.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
