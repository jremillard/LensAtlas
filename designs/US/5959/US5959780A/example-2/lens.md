# Eyepiece for a head-worn display with a freeform prism, 28.72 mm

- lens: US5959780A/example-2
- source: US5959780A
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 28.72
- half_field_deg: 24.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One prism with three curved faces folds the light and
works as the magnifier. The table runs backwards, from the eye to the display. By Olympus, from
the patent "Head-mounted display apparatus comprising a rotationally asymmetric surface".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y and Z from the middle of the pupil, and one
  angle. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C5 for y², C7 for x², C8 for y³ and so
  on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.25), (0, -15.25), (20, 0), (20, 15.25),
  (20, -15.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 33.974 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 13.5066757 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -17.1861911 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 3.3790341 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 4.1791824 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0039706 | -0.0075944 | -0.0039706 | -0.0037062 | -0.0039706 |
| x^0 y^2 | -0.0026152 | -0.0062524 | -0.0026152 | -0.012118 | -0.0026152 |
| x^2 y^1 | -1.512000E-06 | 9.327600E-06 | -1.512000E-06 | 9.976300E-04 | -1.512000E-06 |
| x^0 y^3 | -7.543400E-05 | -1.060500E-05 | -7.543400E-05 | -1.229000E-04 | -7.543400E-05 |
| x^4 y^0 | 1.794600E-07 | -4.990400E-07 | 1.794600E-07 | 2.686100E-05 | 1.794600E-07 |
| x^2 y^2 | 1.335900E-06 | -5.686100E-07 | 1.335900E-06 | -3.893900E-05 | 1.335900E-06 |
| x^0 y^4 | 2.657200E-07 | 8.388200E-07 | 2.657200E-07 | -8.074600E-05 | 2.657200E-07 |
| x^4 y^1 | -2.025800E-07 | -4.419600E-08 | -2.025800E-07 | -3.531000E-07 | -2.025800E-07 |
| x^2 y^3 | -3.036200E-09 | -8.018400E-09 | -3.036200E-09 | -3.424300E-06 | -3.036200E-09 |
| x^0 y^5 | -2.988100E-09 | -2.040300E-10 | -2.988100E-09 | -1.772000E-06 | -2.988100E-09 |
| x^6 y^0 | -2.533500E-09 | -2.800600E-10 | -2.533500E-09 | -5.353100E-08 | -2.533500E-09 |
| x^4 y^2 | -3.897400E-09 | 8.497000E-11 | -3.897400E-09 | 1.483800E-07 | -3.897400E-09 |
| x^2 y^4 | 1.498600E-09 | 3.817000E-10 | 1.498600E-09 | 1.001900E-07 | 1.498600E-09 |
| x^0 y^6 | -3.897800E-10 | 4.414900E-10 | -3.897800E-10 | 1.218500E-07 | -3.897800E-10 |
| x^6 y^1 | -4.241000E-11 | 6.940100E-12 | -4.241000E-11 |  | -4.241000E-11 |
| x^4 y^3 | 7.602600E-11 | 3.322000E-12 | 7.602600E-11 |  | 7.602600E-11 |
| x^2 y^5 | -1.492300E-11 | -1.767700E-10 | -1.492300E-11 |  | -1.492300E-11 |
| x^0 y^7 | 4.310100E-12 | 1.396400E-12 | 4.310100E-12 |  | 4.310100E-12 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 13.983 | -9.46 | 0 | 0 | decenter first |
| 4 | 0 | -11.7669677 | 24.68 | 0 | 0 | decenter first |
| 6 | 0 | 5.0523907 | -24.68 | 0 | 0 | decenter first |
| 8 | 0 | 12.7287286 | -69.93 | 0 | 0 | decenter first |
| 10 | 0 | -10.5132596 | 33.05 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- The patent also gives values of its conditions.

## Notes

- The patent prints the coefficient C32 (x² y⁵) of three-dimensional surface 2 as 1.7677e-10. With
  it the corner of the picture lies 2.9 mm beside its place and the spot there is 2 mm wide. With
  -1.7677e-10 the picture is a rectangle and sharp, and so this is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.165 to
  0.322 mm (rms diameter).
- Focal length: the patent prints none for this example. 28.72 mm was traced with a ray close to
  the axial ray (in y it is 28.15 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
