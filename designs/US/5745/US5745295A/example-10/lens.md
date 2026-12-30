# Eyepiece for a head-worn display with a folded prism, 31.5 mm, 52 x 40.2 degrees

- lens: US5745295A/example-10
- source: US5745295A
- example: Example 10, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 31.45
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
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.579 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -123.867 | 1.4492293 | 1.755 / 27.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | 111.695 | 5.0489298 | 1.5321 / 66.03 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -38.492 | -2.6199526 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -119.606, x: -129.715 | -9.5708677 | 1.4922 / 57.5 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: -55.132, x: -76.621 | -27.7671673 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | anamorphic asphere | y: -119.606, x: -129.715 | 12.4196307 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -66.546 | 3.7764901 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 0 | 2.391560E-07 | -2.696280E-11 | 0 | 0 | 0.266789 | -0.539994 | 0 | 0 |
| 11 | -0.05313 | -0.994091 | -1.880260E-08 | -4.452740E-11 | 0 | 0 | -0.4921 | 0.144836 | 0 | 0 |
| 13 | 0 | 0 | 2.391560E-07 | -2.696280E-11 | 0 | 0 | 0.266789 | -0.639994 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.005 | 13.23 | 0 | 0 | decenter first |
| 4 | 0 | -6.3303408 | 7.47 | 0 | 0 | decenter first |
| 6 | 0 | 13.0928942 | -8.55 | 0 | 0 | decenter first |
| 8 | 0 | -16.0816561 | 25.87 | 0 | 0 | decenter first |
| 10 | 0 | 34.8719214 | -65.51 | 0 | 0 | decenter first |
| 12 | 0 | -23.1654232 | 65.51 | 0 | 0 | decenter first |
| 14 | 0 | -10.5386397 | 33.25 | 0 | 0 | decenter first |
| 16 | 0 | 0.9918622 | 9.8 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.004 to
  0.027 mm (rms diameter).
- Focal length: the patent prints none for this example. 31.45 mm was traced with a ray close to
  the axial ray (in y it is 31.55 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
