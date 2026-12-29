# Folded camera lens with freeform prisms, 3.9 mm

- lens: US7114818B2/example-10
- source: US7114818B2
- example: Example 10, in text.md
- type: camera lens, folded
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- half_field_deg: 32.1
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. Prisms and mirrors behind and in front of
the stop fold the light flat. By Olympus, from the patent "Optical system, and electronic
equipment that incorporates the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter 1.27.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.6), (0, -20.6), (26.6, 0), (26.6, 20.6),
  (26.6, -20.6), (-26.6, 0), (-26.6, 20.6), (-26.6, -20.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.495 / 65 | surface 1 in the patent |
| 2 | sphere | infinity | 0.4 | air | surface 2 in the patent |
| 3 | XY polynomial | infinity | 2.12 | 1.5256 / 56.4 | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -1.45664 | mirror | mirror inside the prism, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -0.6 | air | surface 5 in the patent |
| 8 | sphere | infinity | -0.2 | air | stop, surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | -1.68 | 1.5256 / 56.4 | surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 1.3714687 | mirror | mirror inside the prism, surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0.3194148 | air | surface 9 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 0.3 | 1.5163 / 64.1 | surface 10 in the patent |
| 17 | sphere | infinity | 0.62 | air | surface 11 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.044756 | 3.950700E-05 | 0.075781 | -0.049123 | 0.0040778 | 0.028735 |
| x^0 y^2 | -0.039937 | -0.01058 | 0.12914 | -0.016509 | 0.023644 | 0.021049 |
| x^2 y^1 | 0.0019063 | 5.258800E-04 | 0.0012875 | 0.0011555 | 6.081500E-04 | 0.0028137 |
| x^0 y^3 | 0.0094431 | 2.391100E-04 | -0.005002 | -0.02212 | -1.839600E-04 | 0.019066 |
| x^4 y^0 | -0.0023508 | -2.045600E-05 | -0.0035006 | -0.0071237 | -5.754200E-04 | -0.0044282 |
| x^2 y^2 | -0.009421 | -5.989600E-05 | -0.0044055 | -0.017782 | -0.0011029 | -0.0075164 |
| x^0 y^4 | -0.0071779 | -8.414200E-05 | -0.003511 | -0.0020575 | 3.648100E-04 | 8.901000E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 6 | 0 | 1.45664 | 45 | 0 | 0 | decenter first |
| 9 | 0 | 0 | 0 | 0 | -90 | decenter first |
| 11 | 0 | 0 | -46.11 | 0 | 0 | decenter first |
| 13 | 0 | 1.4303404 | -49.58 | 0 | 0 | decenter first |
| 15 | 0 | -0.021776 | 5.69 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 3.9 | mm | 0.039 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 4.3 | mm | 0.043 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.002 to
  0.007 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
