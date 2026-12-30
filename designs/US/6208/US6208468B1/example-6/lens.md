# Small projection lens with one freeform prism, example 6

- lens: US6208468B1/example-6
- source: US6208468B1
- example: Example 6, in text.md
- type: projection lens
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 47.4
- wavelength_um: 0.58756
- reading: AI

## Description

A small projection lens, made of one plastic prism with the stop in front. The light is thrown
twice inside the prism and crosses its own path. The table runs backwards, from the screen to the
small picture. By Olympus, from the patent "Image-forming optical system and apparatus using the
same".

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
- Stop: surface 1.
- Entrance pupil diameter 0.138.
- Fields, field angle in deg as (x, y): (0, 0), (0, 35), (0, -35), (39.8, 0), (39.8, 35), (39.8,
  -35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | air | stop, surface 1 in the patent |
| 2 | sphere | -4.932 | 12 | 1.5254 / 56.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -7.3910363 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 9.2387953 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 2 | air | surface 5 in the patent |
| 9 | sphere | infinity | 2 | 1.51633 / 64.1 | surface 6 in the patent |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.014353 | 0.012235 | -0.052713 |
| x^0 y^2 | -0.0072939 | 0.017055 | 0.014365 |
| x^2 y^1 | -3.381500E-04 | -1.816900E-04 | -0.0021749 |
| x^0 y^3 | -3.511400E-04 | -2.902100E-05 | -6.036500E-04 |
| x^4 y^0 | 3.278300E-05 | 3.849500E-05 | 0.0011789 |
| x^2 y^2 | -2.639700E-05 | 1.415800E-05 | 0.0024072 |
| x^0 y^4 | 3.170300E-05 | 3.401500E-05 | 0.0010886 |
| x^4 y^1 | -5.242900E-06 | -4.218300E-06 | -2.169200E-04 |
| x^2 y^3 | 5.803900E-06 | 5.359900E-06 | 1.473100E-04 |
| x^0 y^5 | 2.175600E-06 | 1.184600E-06 | 2.557600E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 5 | 0 | -3.0614675 | -45 | 0 | 0 | decenter first |
| 7 | 0 | 3.8268343 | -22.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Focal length: the patent prints none for this example.

## Notes

- Fields: the patent prints the size of the small picture, 4.02 mm and 3.03 mm from the middle in
  x and y. The angles here were found by tracing: they reach this height in x. In y the lens is
  traced to 2.8 mm.
- Entrance pupil: the patent prints a numerical aperture of 0.0129 on the side of the small
  picture. The diameter here is twice that number times the focal length in air.
- Tilts: the table prints 22.5 degrees twice, partly one row too low. They belong to the two
  mirrors, because the axial ray turns by 45 degrees at each.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.001 to
  0.088 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
