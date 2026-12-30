# Eyepiece for a head-worn display with a freeform prism, 29.55 mm

- lens: US5959780A/example-1
- source: US5959780A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 29.55
- half_field_deg: 32.3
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
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 17.25), (0, -17.25), (28.9, 0), (28.9, 17.25),
  (28.9, -17.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.921 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -209.268, x: -95.115 | 4.4418624 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -67.801, x: -58.22 | -22.0144511 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -209.268, x: -95.115 | 1.8356523 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 5.5615909 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 7.838700E-07 | 2.994700E-13 | 1.529700E-14 | -5.028900E-17 | -0.4499 | -7.9471 | 0.6545 | -0.1387 |
| 5 | 0 | 0 | 4.270500E-07 | -7.702900E-11 | 4.079300E-22 | 1.059100E-17 | 0.107 | 0.4967 | 119.38 | -0.0092 |
| 7 | 0 | 0 | 7.838700E-07 | 2.994700E-13 | 1.529700E-14 | -5.028900E-17 | -0.4499 | -7.9471 | 0.6545 | -0.1387 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -18.335 | 12 | 0 | 0 | decenter first |
| 4 | 0 | 29.2537804 | -39.44 | 0 | 0 | decenter first |
| 6 | 0 | -19.7706285 | 39.44 | 0 | 0 | decenter first |
| 8 | 0 | -8.6360652 | 50.56 | 0 | 0 | decenter first |
| 10 | 0 | 9.5956836 | -15.67 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.
- The patent also gives values of its conditions.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.088 to
  0.165 mm (rms diameter).
- Focal length: the patent prints none for this example. 29.55 mm was traced with a ray close to
  the axial ray (in y it is 30.03 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
