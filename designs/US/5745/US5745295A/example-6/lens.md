# Eyepiece for a head-worn display with a folded prism, 30.2 mm, 52 x 40.2 degrees

- lens: US5745295A/example-6
- source: US5745295A
- example: Example 6, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 30.23
- half_field_deg: 31.4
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.1), (0, -20.1), (26, 0), (26, 20.1), (26,
  -20.1).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | air | stop, surface 1 in the patent |
| 2 | sphere | -48.162 | 1.26 | 1.7542 / 28.39 | surface 2 in the patent |
| 3 | sphere | 298.682 | 5.073 | 1.5633 / 63.67 | surface 3 in the patent |
| 4 | sphere | -28.95 | -1.517 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | anamorphic asphere | y: -129.285, x: -72.238 | 3.5260946 | 1.4922 / 57.5 | surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | anamorphic asphere | y: -74.83, x: -63.752 | -27.1455579 | mirror | mirror inside the prism, surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | anamorphic asphere | y: -129.285, x: -72.238 | 11.1737582 | mirror | mirror inside the prism, surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | anamorphic asphere | y: -33.933, x: -34.979 | 4.1762816 | air | surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 0 | 8.069250E-07 | -6.683520E-13 | 0 | 0 | -0.34806 | -3.2759 | 0 | 0 |
| 8 | -0.663288 | -0.64052 | 2.851570E-11 | 8.195810E-12 | 0 | 0 | -17.5479 | -0.745979 | 0 | 0 |
| 10 | 0 | 0 | 8.069250E-07 | -6.683520E-13 | 0 | 0 | -0.34806 | -3.2759 | 0 | 0 |
| 12 | -1.70205 | -4.22517 | -1.751690E-08 | -2.375170E-10 | 0 | 0 | 1.69187 | 2.53944 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | -21.74 | 13.87 | 0 | 0 | decenter first |
| 7 | 0 | 36.6457875 | -42.01 | 0 | 0 | decenter first |
| 9 | 0 | -24.8689722 | 42.01 | 0 | 0 | decenter first |
| 11 | 0 | -1.7226586 | 54.37 | 0 | 0 | decenter first |
| 13 | 0 | 2.8369156 | -13.06 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.011 to
  0.024 mm (rms diameter).
- Focal length: the patent prints none for this example. 30.23 mm was traced with a ray close to
  the axial ray (in y it is 31.22 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
