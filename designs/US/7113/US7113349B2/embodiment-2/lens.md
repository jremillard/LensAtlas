# Receiving lens for light signals with a freeform prism, 105.6 mm

- lens: US7113349B2/embodiment-2
- source: US7113349B2
- example: Second embodiment, optical path 1, in text.md
- type: telescope, folded
- elements: 1
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 105.6
- half_field_deg: 0.7
- wavelength_um: 0.58756
- reading: AI

## Description

A receiving lens for light signals that go through free air, such as laser links between
buildings. A plastic prism with free curved faces gathers a wide beam of light and brings it to a
sensor. By Olympus, from the patent "Decentering optical system and optical system using the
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
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 40.
- Fields, field angle in deg as (x, y): (0, 0), (0, 0.5), (0, -0.5), (0.5, 0), (0.5, 0.5), (0.5,
  -0.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 21.31 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -255.97 | 27.1877802 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -28.7387213 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -255.97 | 15.5266312 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -76.013861 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -10.7613507 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.061300E-07 | -5.126900E-10 | 1.404300E-13 | -9.088900E-18 |
| 7 | 0 | 7.061300E-07 | -5.126900E-10 | 1.404300E-13 | -9.088900E-18 |

| term | surface 5 | surface 11 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.0024539 | 0.0098326 |
| x^0 y^2 | -0.0024885 | 0.039883 |
| x^2 y^1 | 1.596800E-06 | 1.985200E-04 |
| x^0 y^3 | -2.738900E-06 | 3.566900E-04 |
| x^4 y^0 | 1.166000E-07 | 4.704900E-05 |
| x^2 y^2 | -1.819500E-07 | 1.323100E-05 |
| x^0 y^4 | -3.559100E-07 | -8.130800E-05 |
| x^4 y^1 | -1.441400E-09 | -3.642100E-05 |
| x^2 y^3 | 7.475700E-10 |  |
| x^0 y^5 | 5.590400E-09 |  |
| x^6 y^0 | -7.812400E-11 |  |
| x^4 y^2 | -2.190900E-11 |  |
| x^2 y^4 | 2.409300E-10 |  |
| x^0 y^6 | 2.162000E-10 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 6.48 | -10.28 | 0 | 0 | decenter first |
| 4 | 0 | -10.0227895 | 27.58 | 0 | 0 | decenter first |
| 6 | 0 | -3.7037273 | -27.58 | 0 | 0 | decenter first |
| 8 | 0 | 44.757613 | -70.54 | 0 | 0 | decenter first |
| 10 | 0 | -20.307086 | -16.46 | 0 | 0 | decenter first |
| 12 | 0 | 0.437185 | 8.15 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 105.6 | mm | 1.1 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 78.4 | mm | 0.78 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.05 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.064 to
  0.106 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- Table 1 of the patent prints F/D 2.64 in x and 1.96 in y with D = 40 mm.
- The light has a wavelength of 780 nm, where the text gives an index of 1.519 for the prism. The
  table and the printed focal lengths are for the index 1.5254 of the d line, so that is used
  here.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
