# Upright picture prism that is also a lens, freeform, 65.5 mm

- lens: US6008948A/example-2
- source: US6008948A
- example: Example 2, in text.md
- type: telescope, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 65.5
- half_field_deg: 5.4
- wavelength_um: 0.58756
- reading: AI

## Description

Two plastic prisms that fold the light and form a picture at the same time, with the stop between
them. The faces are free curved, so the block of prisms also forms the picture. It stands in the
place of the prism that turns the picture upright in a pair of binoculars, a Schmidt prism. By
Olympus, from the patent "Prism optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as X, Y, Z and the angle alpha, from the vertex of the
  first free-form surface. A surface without them stands at the distance printed for the one
  before. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter 12.
- Fields, field angle in deg as (x, y): (0, 0), (0, 4.365), (0, -4.365), (3.275, 0), (3.275,
  4.365), (3.275, -4.365).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 3.7369 | 1.5254 / 55.78 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -7.2485496 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 14.4557819 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 0.5078201 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 6.0674628 | air | stop, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 4.9581646 | 1.5254 / 55.78 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -9.3922 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 11.265517 | mirror | mirror inside the prism, roof, taken as a plane, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 4.9581646 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 9.8 | air | surface 10 in the patent |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0072691 | -0.0057123 | -0.007545 | -0.0057123 | -0.0063367 | -0.0066868 | -0.0063367 | -0.0066868 |
| x^0 y^2 | -0.0084338 | -0.0016485 | 0.0071321 | -0.0016485 | 0.0056909 | 0.010838 | 0.0056909 | 0.010838 |
| x^2 y^1 | -5.680600E-04 | 5.730600E-05 | 1.417700E-04 | 5.730600E-05 | -8.819200E-06 | 2.359000E-04 | -8.819200E-06 | 2.359000E-04 |
| x^0 y^3 | 4.912900E-04 | 2.084600E-05 | -2.437500E-04 | 2.084600E-05 | -7.547400E-05 | -3.395700E-04 | -7.547400E-05 | -3.395700E-04 |
| x^4 y^0 | -2.451300E-06 | 8.332700E-07 | 2.381400E-07 | 8.332700E-07 | -8.502600E-06 | -1.733200E-07 | -8.502600E-06 | -1.733200E-07 |
| x^2 y^2 | -3.958000E-05 | -5.922900E-06 | 7.977100E-06 | -5.922900E-06 |  |  |  |  |
| x^0 y^4 | 8.403700E-05 | 3.804800E-06 | 6.796900E-06 | 3.804800E-06 | -4.144000E-06 | -4.801600E-06 | -4.144000E-06 | -4.801600E-06 |
| x^4 y^1 | 4.609000E-08 | 1.281100E-07 | 2.175000E-07 | 1.281100E-07 | 3.095900E-07 | 1.287800E-07 | 3.095900E-07 | 1.287800E-07 |
| x^2 y^3 | -1.435600E-06 | -8.713900E-08 | -2.409900E-07 | -8.713900E-08 | 2.030000E-07 | 5.337500E-07 | 2.030000E-07 | 5.337500E-07 |
| x^0 y^5 | 3.363900E-06 | 4.340400E-08 | -6.721700E-08 | 4.340400E-08 | 4.216800E-07 | -6.514300E-08 | 4.216800E-07 | -6.514300E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -50.8281 | 0 | 0 | decenter first |
| 4 | 0 | -17.3775742 | -27.5103 | 0 | 0 | decenter first |
| 6 | 0 | 12.0644904 | 27.5103 | 0 | 0 | decenter first |
| 8 | 0 | -16.6264602 | 2.0071 | 0 | 0 | decenter first |
| 10 | 0 | 8.4167241 | -0.5779 | 0 | 0 | decenter first |
| 12 | 0 | -5.7845651 | 49.3989 | 0 | 0 | decenter first |
| 14 | 0 | 11.4591 | 67.5 | 0 | 0 | decenter first |
| 16 | 0 | -2.7467074 | -116.8989 | 0 | 0 | decenter first |
| 18 | 0 | -5.7845651 | 49.3989 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.028 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- One face of the prisms is a roof of two planes. The patent gives it as one plane, and so it is
  here. The roof only swaps left and right in the picture.
- Field: the text prints 6.55 by 8.73 degrees as "field angle". It is taken as the full angle,
  because the picture is sharp over it.
- Focal length: the patent prints none for this example. 65.5 mm was traced with a ray close to
  the axial ray (in y it is 58.3 mm).
- Check: rays were traced to the image for all fields. They meet within 0.09 to 1.08 mm (rms
  diameter).
- The sister patent US6278556B1 prints the same examples again. In three places its numbers are
  used, because the picture is sharper with them: C_5 of free-form surface 1 is -8.4338E-03 (here
  -8.4338E-02, with which the light is out of focus by many mm), C_14 of free-form surface 2 is
  -5.9229E-06 (here E-08), and the first coefficient of free-form surface 5 is C_5 (here C_6,
  which would twist the face to one side).
- The picture is less sharp than in example 1. Perhaps both patents share one more misprint.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
