# Folded camera lens with freeform prisms, 11.44 mm

- lens: US6464363B1/example-1
- source: US6464363B1
- example: Example 1, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 11.44
- half_field_deg: 17.8
- wavelength_um: 0.58756
- reading: AI

## Description

A small lens for an electronic camera. A mirror that changes its shape behind a plastic prism with
free curved faces focuses the picture, so no part moves. By Olympus, from the patent "Variable
mirror, optical apparatus and decentered optical system which include variable mirror, variable-
optical characteristic optical element or combination thereof".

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
- Entrance pupil diameter 1.987.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.92), (0, -10.92), (14.43, 0), (14.43,
  10.92), (14.43, -10.92).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5.51 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -6.7527879 | mirror | mirror that changes its shape, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 1.9657004 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 0 | air | surface 4 in the patent |
| 8 | sphere | infinity | 1 | 1.5163 / 64.1 | surface 5 in the patent |
| 9 | sphere | infinity | 0.5 | air | surface 6 in the patent |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.025031 | -0.0072454 |
| x^0 y^2 | -0.022039 | -0.0036417 |
| x^2 y^1 | -2.931700E-05 | 8.504000E-04 |
| x^0 y^3 | -1.293700E-04 | 6.104300E-04 |
| x^4 y^0 | -2.921800E-05 | -1.210300E-04 |
| x^2 y^2 | 3.747000E-04 | 1.910900E-04 |
| x^0 y^4 | -3.534500E-04 | -3.321500E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -19.22 | 0 | 0 | decenter first |
| 4 | 0 | -2.3584646 | 21.63 | 0 | 0 | decenter first |
| 6 | 0 | -1.758898 | 41.59 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.096 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.030 to
  0.193 mm (rms diameter).
- Focal length: the text gives 7.75 mm. Rays close to the axial ray give 11.436 mm in x and 11.498
  mm in y, so it is not compared.
- A face that is used more than once has a row for each pass.
- The table is for a far object, position 1 of the patent. For objects at 1000 mm and 100 mm the
  patent prints other coefficients of the mirror that changes its shape and leaves the rest as it
  is.
- Entrance pupil: the printed focal length of 7.75 mm divided by the printed F/3.9.
- The middle of the picture lies 0.06 mm beside the axis. For the two other positions the patent
  prints a shift Y of -6.20 instead of -6.29 for the image side.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
