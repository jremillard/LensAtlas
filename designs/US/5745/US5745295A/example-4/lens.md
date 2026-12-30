# Eyepiece for a head-worn display with a folded prism, 30.2 mm, 55 x 42.6 degrees

- lens: US5745295A/example-4
- source: US5745295A
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 30.21
- half_field_deg: 33.0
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 21.3), (0, -21.3), (27.5, 0), (27.5, 21.3),
  (27.5, -21.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 21.987 | air | stop, surface 1 in the patent |
| 2 | sphere | -118.865 | 1.5 | 1.755 / 27.6 | surface 2 in the patent |
| 3 | sphere | 89.963 | 1 | air | surface 3 in the patent |
| 4 | sphere | 237.957 | 5.986 | 1.5216 / 66.93 | surface 4 in the patent |
| 5 | sphere | -33.55 | -5.045 | air | surface 5 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -129.446, x: -73.157 | -3.2900568 | 1.4922 / 57.5 | surface 6 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -82.878, x: -67.122 | -39.651361 | mirror | mirror inside the prism, surface 7 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: -129.446, x: -73.157 | 9.0547126 | mirror | mirror inside the prism, surface 8 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -37.443 | 3.8308177 | air | surface 9 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 0 | 7.702050E-07 | -9.977810E-16 | 0 | 0 | -0.432542 | -12.9518 | 0 | 0 |
| 9 | 0.058392 | -0.298929 | 2.680630E-11 | -2.801130E-11 | 0 | 0 | -32.3471 | 0.273867 | 0 | 0 |
| 11 | 0 | 0 | 7.702050E-07 | -9.977810E-16 | 0 | 0 | -0.432542 | -12.9518 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 6 | 0 | -40.574 | 16.62 | 0 | 0 | decenter first |
| 8 | 0 | 55.9452029 | -48.4 | 0 | 0 | decenter first |
| 10 | 0 | -39.6037848 | 48.4 | 0 | 0 | decenter first |
| 12 | 0 | 14.1197381 | 44.04 | 0 | 0 | decenter first |
| 14 | 0 | 3.9621712 | -15.23 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.041 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.013 to
  0.055 mm (rms diameter).
- Focal length: the patent prints none for this example. 30.21 mm was traced with a ray close to
  the axial ray (in y it is 31.67 mm).
- A face that is used more than once has a row for each pass.
- The patent prints surface 8 and surface 6 as the same face, used twice, but with a different
  shape. That is a misprint: with the shape of surface 6 for both, the picture is sharp.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
