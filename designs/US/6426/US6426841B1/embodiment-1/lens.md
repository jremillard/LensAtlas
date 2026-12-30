# Folded camera lens with 4 mirrors in one block, 4.23 mm, 52.6 x 40.6 degrees

- lens: US6426841B1/embodiment-1
- source: US6426841B1
- example: Embodiment 1, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block: a piece of glass or plastic with a curved face where the light goes
in, four curved mirrors that throw it to and fro inside, and a curved face where it goes out. The
mirrors are tilted and have no axis of symmetry, only a plane. The block is cemented from two
glasses, with the cement layer behind the second mirror. A plate stands in front of the sensor. By
Canon, from the patent "Optical apparatus".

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
- Entrance pupil diameter 1.36.
- Fields, field angle in deg as (x, y): (0, 0), (0, 26.3), (0, -26.3), (20.3, 0), (20.3, 26.3),
  (20.3, -26.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.1 | air | stop, surface 1 in the patent |
| 2 | sphere | 16.41 | 5.5 | 1.48749 / 70.21 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -4.2463296 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 5.5432772 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | 3.551 | 7.5 | 1.6485 / 53.03 | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | -5.0502853 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 5.2985637 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | 11.434 | 1.1 | air | surface 8 in the patent |
| 15 | sphere | infinity | 4 | 1.51633 / 64.15 | surface 9 in the patent |
| 16 | sphere | infinity | 1.46 | air | surface 10 in the patent |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 10 | surface 12 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0476364 | 0.0266878 | -0.0123655 | 0.0272025 |
| x^0 y^2 | -0.0408802 | 0.00802143 | -0.006064 | 0.0260879 |
| x^2 y^1 | -0.00151169 | -2.851430E-04 | 0.00140444 | 6.068340E-04 |
| x^0 y^3 | -5.787390E-05 | 0.00127026 | 0.00137927 | 5.095840E-04 |
| x^4 y^0 | 2.857340E-05 | -1.370980E-04 | 9.689350E-05 | 4.847900E-05 |
| x^2 y^2 | 4.309330E-04 | 1.360270E-04 | 2.107250E-05 | 9.222390E-05 |
| x^0 y^4 | 2.170860E-04 | 5.533180E-04 | 2.320310E-04 | 1.213120E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 5 | 0 | -1.7588873 | -45 | 0 | 0 | decenter first |
| 7 | 0 | 2.2961006 | -22.5 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 21 | 0 | 0 | decenter first |
| 11 | 0 | 1.938922 | 45 | 0 | 0 | decenter first |
| 13 | 0 | -2.3590725 | 24 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y | image height in y, mean of the two sides | (0, 26.3) and (0, -26.3) | 1.9 | mm | 0.095 | printed | data of the embodiment, image size |
| height_x | image height in x | (20.3, 0) | 1.45 | mm | 0.072 | printed | data of the embodiment, image size |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.018 to
  0.027 mm (rms diameter).
- Focal length: the patent prints none for it. 4.23 mm was traced with a ray close to the middle
  ray (in y it is 3.94 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
