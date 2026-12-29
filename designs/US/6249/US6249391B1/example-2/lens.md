# Folded camera lens with freeform prism, 6.05 mm, F/2.8

- lens: US6249391B1/example-2
- source: US6249391B1
- example: Example 2, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 6.05
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. One prism does all the work, behind the
stop. By Olympus, from the patent "Image-forming optical system".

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
- Stop: surface 1.
- Entrance pupil diameter 2.161.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.35), (0, -20.35), (26.31, 0), (26.31,
  20.35), (26.31, -20.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.01 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 1.57 | 1.5254 / 56.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -6.1357405 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -4.198524 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 6.2867844 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 0.201173 | air | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.028604 | -0.0046856 | -0.018828 | 0.014421 |
| x^0 y^2 | -0.0082434 | 0.0038356 | -0.022522 | 0.0039229 |
| x^2 y^1 | -0.0011789 | -2.416600E-04 | 1.843900E-04 | 8.373800E-04 |
| x^0 y^3 | 3.026600E-04 | -2.375300E-04 | 3.961600E-05 | 5.448200E-04 |
| x^4 y^0 | 0.0013795 | 4.165800E-04 | -1.170800E-05 | 2.829000E-05 |
| x^2 y^2 | 7.360200E-04 | 9.686500E-05 | -1.152800E-05 | 8.202300E-05 |
| x^0 y^4 | -5.706800E-05 | 5.010700E-06 | -5.086700E-05 | 7.654900E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -50.54 | 0 | 0 | decenter first |
| 5 | 0 | -7.4468845 | 104.06 | 0 | 0 | decenter first |
| 7 | 0 | -1.9946169 | -51.96 | 0 | 0 | decenter first |
| 9 | 0 | 3.1423146 | -26.58 | 0 | 0 | decenter first |
| 11 | 0 | 0.0054262 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system | 6.05 | mm | 0.06 | printed | text, description of the examples |
| f_y | focal length in y | the same in y | 5.74 | mm | 0.057 | printed | text, description of the examples |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.31, 0) | 2.69 | mm | 0.13 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.35) | 2.015 | mm | 0.16 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.008 to
  0.054 mm (rms diameter).
- A face that is used more than once has a row for each pass.
- Entrance pupil: the patent prints only F/2.8. The diameter is the focal length in x divided by
  it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
