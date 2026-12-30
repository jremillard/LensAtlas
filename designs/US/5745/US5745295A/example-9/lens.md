# Eyepiece for a head-worn display with a folded prism, 29.7 mm, 52 x 40.2 degrees

- lens: US5745295A/example-9
- source: US5745295A
- example: Example 9, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 29.69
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
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20.979 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -81.18 | 0.8431466 | 1.755 / 27.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | 120.524 | 0.7412819 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 239.193 | 7.0902171 | 1.487 / 70.4 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -31.911 | 0.6368376 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: -212.927, x: -111.727 | -2.2930371 | 1.4922 / 57.5 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | anamorphic asphere | y: -82.274, x: -73.503 | -36.6339485 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | anamorphic asphere | y: -212.927, x: -111.727 | 6.6713633 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | anamorphic asphere | y: -47.841, x: -44.147 | 3.3090016 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 | 0 | 0 | 7.859600E-07 | -1.437290E-10 | 0 | 0 | -0.466856 | -0.5641 | 0 | 0 |
| 13 | -0.41765 | -0.796592 | 2.846430E-08 | -3.604230E-11 | 0 | 0 | 0.950703 | 0.142203 | 0 | 0 |
| 15 | 0 | 0 | 7.859600E-07 | -1.437290E-10 | 0 | 0 | -0.466856 | -0.5641 | 0 | 0 |
| 17 | -0.586707 | 0.255389 | 3.866190E-08 | 2.164080E-11 | 0 | 0 | -0.0617605 | -0.855834 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.731 | 9.33 | 0 | 0 | decenter first |
| 4 | 0 | 8.018772 | 1.58 | 0 | 0 | decenter first |
| 6 | 0 | 10.3035292 | 0.55 | 0 | 0 | decenter first |
| 8 | 0 | -10.7098033 | -2.63 | 0 | 0 | decenter first |
| 10 | 0 | -34.3594669 | 4.68 | 0 | 0 | decenter first |
| 12 | 0 | 51.3605001 | -48 | 0 | 0 | decenter first |
| 14 | 0 | -36.0709412 | 48 | 0 | 0 | decenter first |
| 16 | 0 | 0.2792583 | 47.46 | 0 | 0 | decenter first |
| 18 | 0 | 8.3114522 | -17.59 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.006 to
  0.009 mm (rms diameter).
- Focal length: the patent prints none for this example. 29.69 mm was traced with a ray close to
  the axial ray (in y it is 31.63 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
