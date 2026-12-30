# Small projection lens with one freeform prism, example 5

- lens: US6208468B1/example-5
- source: US6208468B1
- example: Example 5, in text.md
- type: projection lens
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 18.2
- wavelength_um: 0.58756
- reading: AI

## Description

A small projection lens, made of one plastic prism. The light is thrown twice inside the prism and
crosses its own path. The table runs backwards, from the screen to the small picture. By Olympus,
from the patent "Image-forming optical system and apparatus using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives distances along the axial ray and the tilt of each mirror against that ray. The
  shifts and tilts here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index as printed; the patent prints no Abbe numbers for this example. The Abbe numbers 56.2 and
  64.1 are those that the patent prints for the same materials in its examples 7 to 10.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 0.408.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.9), (0, -11.9), (14.2, 0), (14.2, 11.9),
  (14.2, -11.9).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 12 | 1.5254 / 56.2 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -7.3910363 | mirror | stop, mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 11.0865544 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -9.002 | 2 | air | surface 4 in the patent |
| 8 | sphere | infinity | 2 | 1.51633 / 64.1 | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.07839 | -0.010185 | 0.013793 |
| x^0 y^2 | 0.01573 | 0.032524 | 0.027073 |
| x^2 y^1 | 2.978700E-04 | -6.867400E-04 | -3.822700E-05 |
| x^0 y^3 | 4.514900E-04 | -0.0017137 | -3.608200E-04 |
| x^4 y^0 | 3.147700E-04 | 2.060100E-05 | -5.044600E-05 |
| x^2 y^2 | 4.586500E-04 | -5.187800E-04 | -1.475300E-04 |
| x^0 y^4 | -5.589200E-05 | -3.912500E-04 | 1.038000E-05 |
| x^4 y^1 | -1.006500E-05 |  | 3.179900E-07 |
| x^2 y^3 | -8.380000E-05 |  | -1.299500E-05 |
| x^0 y^5 | 6.438500E-06 |  | -2.237500E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 4 | 0 | -3.0614675 | -45 | 0 | 0 | decenter first |
| 6 | 0 | 4.5922012 | -22.5 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 4.49 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Focal length: the patent prints none for this example.

## Notes

- Fields: the patent prints the size of the small picture, 1.447 mm and 1.0915 mm from the middle
  in x and y. The angles here were found by tracing: they reach this height in x, and in y.
- Entrance pupil: the patent prints a numerical aperture of 0.0357 on the side of the small
  picture. The diameter here is twice that number times the focal length in air.
- Tilts: the table prints 22.5 degrees twice, partly one row too low. They belong to the two
  mirrors, because the axial ray turns by 45 degrees at each.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.004 to
  0.008 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- Misprint: for the first mirror the patent prints C_15 (x^3 y), 2.0601 x 10^-5. The lens is the
  same on both sides and all its other faces have no such term but C_16 (x^4), so it is read as
  C_16. The picture is as sharp with either; with a wider pupil it is sharper with C_16.
