# Eyepiece for a head-worn display with a folded prism, 26.7 mm, 60 x 46.8 degrees

- lens: US5886824A/example-1
- source: US5886824A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 26.66
- half_field_deg: 35.8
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 23.4), (0, -23.4), (30, 0), (30, 23.4), (30,
  -23.4).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.766 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 144.177 | 7.708 | 1.62 / 60.3 | surface 2 in the patent |
| 4 | sphere | -269.75 | -1.3179731 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | anamorphic asphere | y: -550.143, x: -156.685 | 0.4988041 | 1.5254 / 56.25 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | anamorphic asphere | y: -82.166, x: -68.757 | -20.9935649 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | anamorphic asphere | y: -550.143, x: -156.685 | 14.9984974 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | anamorphic asphere | y: -66.514, x: -200.496 | 2.7424746 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 0 | 4.720400E-07 | -2.185100E-10 | 0 | 0 | -0.78185 | -0.76833 | 0 | 0 |
| 8 | -2.7751 | -2.9685 | -5.667800E-07 | 2.018800E-11 | 0 | 0 | 0.043483 | 1.0417 | 0 | 0 |
| 10 | 0 | 0 | 4.720400E-07 | -2.185100E-10 | 0 | 0 | -0.78185 | -0.76833 | 0 | 0 |
| 12 | 0 | 0 | -1.593500E-06 | -2.438200E-10 | 1.782900E-12 | 5.352300E-16 | 2.926 | -0.59628 | 0.91858 | 1.831 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 24.357 | 14.98 | 0 | 0 | decenter first |
| 5 | 0 | -37.6694483 | 5.43 | 0 | 0 | decenter first |
| 7 | 0 | 29.1008703 | -45.18 | 0 | 0 | decenter first |
| 9 | 0 | -20.1588613 | 45.18 | 0 | 0 | decenter first |
| 11 | 0 | -2.6263701 | 44.67 | 0 | 0 | decenter first |
| 13 | 0 | -5.7145942 | -0.76 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.016 to
  0.049 mm (rms diameter).
- Focal length: the patent prints none for this example. 26.66 mm was traced with a ray close to
  the axial ray (in y it is 26.35 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
