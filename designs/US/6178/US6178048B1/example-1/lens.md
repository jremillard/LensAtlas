# Folded camera lens with freeform prisms, 5.58 mm

- lens: US6178048B1/example-1
- source: US6178048B1
- example: Example 1, in text.md
- type: camera lens, folded
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 5.58
- half_field_deg: 31.5
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. Two prisms stand one behind the other with
the stop between them. By Olympus, from the patent "Image-forming optical system".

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
- Stop: surface 13.
- Entrance pupil diameter 1.78.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.2), (0, -20.2), (26.1, 0), (26.1, 20.2),
  (26.1, -20.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 5.1178556 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -3.2617624 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -8.1469359 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.1178556 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 3.695833 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 1.32 | air | stop, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -38.45 | 3.8180967 | 1.4924 / 57.6 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -2.8279669 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 5.175592 | mirror | mirror inside the prism, surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 3.5048312 | air | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 3.92 | 1.5163 / 64.1 | surface 12 in the patent |
| 24 | sphere | infinity | 1.6 | air | surface 13 in the patent |
| 25 | sphere | infinity | 0.75 | 1.4875 / 70.2 | surface 14 in the patent |
| 26 | sphere | infinity | 1.21 | air | surface 15 in the patent |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 17 | surface 19 | surface 21 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.016583 | 0.01004 | 0.012925 | 0.016583 | 0.01004 | 0.025649 | 0.030956 | 0.025649 |
| x^0 y^2 | 0.010361 | 0.011058 | 0.0055608 | 0.010361 | 0.011058 | 0.011135 | 0.026443 | 0.011135 |
| x^2 y^1 | -1.452900E-04 | 2.963600E-04 | 2.128800E-04 | -1.452900E-04 | 2.963600E-04 | -2.787500E-04 | 2.595400E-04 | -2.787500E-04 |
| x^0 y^3 | -1.325700E-04 | -3.173800E-04 | -9.667900E-04 | -1.325700E-04 | -3.173800E-04 | -4.333400E-07 | 2.327700E-04 | -4.333400E-07 |
| x^4 y^0 | -4.024400E-05 | -2.549200E-05 | -1.410200E-05 | -4.024400E-05 | -2.549200E-05 | -2.000200E-05 | 3.023000E-05 | -2.000200E-05 |
| x^2 y^2 | -2.559100E-05 | -9.147400E-05 | 9.110000E-05 | -2.559100E-05 | -9.147400E-05 | -5.146100E-05 | 4.684000E-05 | -5.146100E-05 |
| x^0 y^4 | 3.299900E-06 | 7.786000E-06 | -3.315700E-05 | 3.299900E-06 | 7.786000E-06 | -7.506000E-06 | 2.824100E-05 | -7.506000E-06 |
| x^4 y^1 | 3.094000E-06 | 1.802200E-06 | 8.016400E-06 | 3.094000E-06 | 1.802200E-06 | -4.668700E-06 | 9.134700E-08 | -4.668700E-06 |
| x^2 y^3 | -6.742600E-06 | 5.958100E-06 | -8.372100E-06 | -6.742600E-06 | 5.958100E-06 | 5.930100E-06 | 1.683500E-06 | 5.930100E-06 |
| x^0 y^5 | -1.581600E-07 | 3.278100E-07 | 5.648600E-06 | -1.581600E-07 | 3.278100E-07 | -1.803300E-07 | 1.025600E-06 | -1.803300E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.43 | -22.99 | 0 | 0 | decenter first |
| 4 | 0 | -0.9438504 | -39.23 | 0 | 0 | decenter first |
| 6 | 0 | -4.600468 | 107.35 | 0 | 0 | decenter first |
| 8 | 0 | -2.6559999 | -68.12 | 0 | 0 | decenter first |
| 10 | 0 | -0.9438504 | -39.23 | 0 | 0 | decenter first |
| 12 | 0 | 5.8576803 | -19 | 0 | 0 | decenter first |
| 14 | 0 | 0 | -2.92 | 0 | 0 | decenter first |
| 16 | 0 | -0.1346746 | 61.42 | 0 | 0 | decenter first |
| 18 | 0 | 4.7823324 | 38.08 | 0 | 0 | decenter first |
| 20 | 0 | -2.0202345 | -38.08 | 0 | 0 | decenter first |
| 22 | 0 | 2.4849061 | 22.73 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.1, 0) | 2.5 | mm | 0.12 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.2) | 1.8 | mm | 0.14 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The table of surfaces names a free-form surface 6 that the patent gives no numbers for. It has
  the same place as free-form surface 4, so it is the same face, used twice. Traced with it, the
  picture is sharp.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.003 to
  0.019 mm (rms diameter).
- Focal length: the text says that the focal length corresponds to 5 mm. For this example 5.58 mm
  was traced with a ray close to the axial ray (in y it is 5.07 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
