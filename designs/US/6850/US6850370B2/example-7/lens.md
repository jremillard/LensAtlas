# Folded camera lens, two prisms with four freeform mirrors, 3.24 mm, 52.6 x 40.6 degrees

- lens: US6850370B2/example-7
- source: US6850370B2
- example: Example 7, in text.md
- type: camera lens, folded
- elements: 2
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

A camera lens in two blocks of plastic, each with two curved mirrors inside and curved faces where
the light goes in and out. The mirrors are tilted and have no axis of symmetry, only a plane. The
path of the light crosses itself in two triangles, which makes the lens very small. There is a
picture in the middle of the path. By Olympus, from the patent "Image-forming optical system".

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
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.11 | air | stop, surface 1 in the patent |
| 2 | sphere | infinity | 0 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 5.52 | 1.4924 / 57.6 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -4.0435135 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 4.7402626 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 0 | air | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 1.31 | air | surface 7 in the patent |
| 13 | sphere | infinity | 0 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 6.9567287 | 1.4924 / 57.6 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -2.666597 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 5.4953686 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 0 | air | surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 2.11 | air | surface 13 in the patent |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 15 | surface 17 | surface 19 | surface 21 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.079718 | -0.046138 | 0.013369 | -0.15289 | -0.086606 | -0.018763 | 0.031927 | 0.082308 |
| x^0 y^2 | -0.011269 | -0.048462 | 0.0090659 | -0.14219 | -0.039618 | -0.022577 | 0.016149 | 0.046678 |
| x^2 y^1 | -0.010176 | -4.493500E-05 | 0.0097824 | 0.0050554 | -0.0052433 | -5.403300E-04 | -0.0015527 | -0.027504 |
| x^0 y^3 | -0.026805 | -7.764800E-04 | -0.0017847 | -0.008566 | -0.020308 | -3.677400E-04 | -9.918800E-04 | 0.0049285 |
| x^4 y^0 | 0.001679 | 5.465400E-04 | -0.001022 | -0.0014963 | -1.641000E-04 | 5.294700E-05 | 6.775900E-05 | 3.188900E-04 |
| x^2 y^2 | 0.0015078 | -2.271800E-04 | -0.002019 | 8.848000E-04 | 7.693500E-04 | -5.796400E-05 | -8.452200E-05 | 0.0014557 |
| x^0 y^4 | -0.006375 | -1.474700E-04 | -0.0012885 | -7.784000E-04 | -5.755300E-04 | -7.944000E-06 | 1.192700E-05 | 0.0060455 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0.81 | 0 | 0 | decenter first |
| 5 | 0 | 0.05 | -19.05 | 0 | 0 | decenter first |
| 7 | 0 | -1.3543998 | -43.04 | 0 | 0 | decenter first |
| 9 | 0 | 2.1600951 | -34.6 | 0 | 0 | decenter first |
| 11 | 0 | 0 | 15.12 | 0 | 0 | decenter first |
| 14 | 0 | 0 | -13.38 | 0 | 0 | decenter first |
| 16 | 0 | -1.0894153 | 38.42 | 0 | 0 | decenter first |
| 18 | 0 | 1.5025846 | 54.31 | 0 | 0 | decenter first |
| 20 | 0 | -2.5393353 | 22.71 | 0 | 0 | decenter first |
| 22 | 0 | 0 | 3.14 | 0 | 0 | decenter first |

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
  the mirrors. Surfaces 4 to 7 count from the tilted axes of surface 3, and surfaces 9 to 13 from
  surface 8 as printed. With this the middle ray meets every printed point within 0.01 mm.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.006 to
  0.017 mm (rms diameter).
- The text prints one focal length for all examples, 3.24 mm. Traced close to the middle ray it is
  3.28 mm in x and 3.30 mm in y.
- The patent prints the distance of the object as -1000, counted against the light. It is read as
  an object 1 m in front of the lens.
- Misprint: C_11 of surface 11 is printed as 6.7759E-06. US6829113B2, a patent of the same family
  with the same tables, prints 6.7759E-05. With that the picture is sharp to 0.006 to 0.017 mm,
  with the other one to 0.010 to 0.035 mm, so 6.7759E-05 is used.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
