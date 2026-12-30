# Eyepiece for a head-worn display with a folded prism, 28.2 mm, 60 x 46.8 degrees

- lens: US5745295A/example-8
- source: US5745295A
- example: Example 8, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 28.21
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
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
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.512 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -49.872 | 0.3669706 | 1.755 / 27.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | 304.607 | 0.5334923 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 2434.023 | 7.199 | 1.4872 / 70.38 | surface 4 in the patent |
| 8 | even asphere | -26.454 | -3.1475609 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | anamorphic asphere | y: -239.813, x: -107.325 | 0.5262312 | 1.4922 / 57.5 | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | anamorphic asphere | y: -79.714, x: -68.387 | -29.8839018 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | anamorphic asphere | y: -239.813, x: -107.325 | 11.4228465 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | anamorphic asphere | y: -44.609, x: -44.609 | 3.9219449 | air | surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.075972 | -3.507520E-06 | 1.555700E-08 | -4.502900E-11 | 8.160100E-14 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 0 | 6.062920E-07 | -5.672350E-11 | 0 | 0 | -0.394276 | -0.350307 | 0 | 0 |
| 12 | -0.712902 | -1.05791 | -3.989410E-08 | 4.056760E-16 | 0 | 0 | 0.555763 | 24.5123 | 0 | 0 |
| 14 | 0 | 0 | 6.062920E-07 | -5.672350E-11 | 0 | 0 | -0.394276 | -0.350307 | 0 | 0 |
| 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -4.237 | 9.03 | 0 | 0 | decenter first |
| 4 | 0 | 2.1380955 | -2.34 | 0 | 0 | decenter first |
| 6 | 0 | 4.0356291 | 0.18 | 0 | 0 | decenter first |
| 9 | 0 | -24.7903711 | 12.47 | 0 | 0 | decenter first |
| 11 | 0 | 41.1037597 | -45.9 | 0 | 0 | decenter first |
| 13 | 0 | -28.2267319 | 45.9 | 0 | 0 | decenter first |
| 15 | 0 | -0.7949164 | 49.66 | 0 | 0 | decenter first |
| 17 | 0 | 2.3731224 | -11.01 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.021 to
  0.059 mm (rms diameter).
- Focal length: the patent prints none for this example. 28.21 mm was traced with a ray close to
  the axial ray (in y it is 28.47 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
