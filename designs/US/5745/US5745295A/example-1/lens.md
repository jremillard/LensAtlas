# Eyepiece for a head-worn display with a folded prism, 28.3 mm, 55 x 42.7 degrees

- lens: US5745295A/example-1
- source: US5745295A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 28.26
- half_field_deg: 33.1
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism whose faces have different curves in x and y, and a small display. The light is
thrown to and fro inside the prism, so the display can sit close to the head. A lens stands
between the eye and the prism. By Olympus, from the patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as shift Y, distance Z from surface 1 and tilt. Where it
  gives no Z, the distance behind the surface before counts along the axis of the pupil. The
  shifts, tilts and distances here were calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 21.35), (0, -21.35), (27.5, 0), (27.5, 21.35),
  (27.5, -21.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | air | stop, surface 1 in the patent |
| 2 | sphere | -79.853 | 2.252 | 1.487 / 70.4 | surface 2 in the patent |
| 3 | sphere | -42.976 | 0.551 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -103.131, x: -55.078 | 6.514666 | 1.4922 / 57.5 | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -64.331, x: -54.177 | -20.0322221 | mirror | mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -103.131, x: -55.078 | 7.5284465 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -117.214 | 3.9612535 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 1.498330E-06 | -1.784080E-16 | 0 | 0 | -0.240217 | 61.7509 | 0 | 0 |
| 7 | -0.570247 | -1.12113 | -2.166790E-09 | -1.655840E-10 | 0 | 0 | -1.25356 | 0.100173 | 0 | 0 |
| 9 | 0 | 0 | 1.498330E-06 | -1.784080E-16 | 0 | 0 | -0.240217 | 61.7509 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -13 | 9.92 | 0 | 0 | decenter first |
| 6 | 0 | 24.122957 | -38.18 | 0 | 0 | decenter first |
| 8 | 0 | -14.9354614 | 38.18 | 0 | 0 | decenter first |
| 10 | 0 | -8.5265303 | 52.52 | 0 | 0 | decenter first |
| 12 | 0 | 1.4756668 | -7.93 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.025 to
  0.059 mm (rms diameter).
- Focal length: the patent prints none for this example. 28.26 mm was traced with a ray close to
  the axial ray (in y it is 30.94 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
