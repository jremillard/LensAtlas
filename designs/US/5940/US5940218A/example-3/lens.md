# Eyepiece for a head-worn display with a folded prism, 43.9 mm, 55 x 42.7 degrees

- lens: US5940218A/example-3
- source: US5940218A
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 43.92
- half_field_deg: 33.1
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism whose faces have different curves in x and y, and a small display. The light is
thrown to and fro inside the prism, so the display can sit close to the head. By Olympus, from the
patent "Optical system and optical apparatus".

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
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 21.322 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: 143.843, x: 29.666 | 18.0942043 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -184.192, x: -456.655 | -25.6529739 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: 70.86, x: 166.306 | 25.2041282 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -184.192, x: -456.655 | 6.9750587 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -4.18065 | -10.678912 | -1.358390E-08 | -5.146640E-10 | 0 | 0 | 8.40197 | -0.552947 | 0 | 0 |
| 5 | -5.539583 | -2.917159 | -8.146660E-08 | 2.567060E-12 | 0 | 0 | 0.356072 | -0.517181 | 0 | 0 |
| 7 | -1.385752 | -8.773779 | 3.691190E-07 | -1.170430E-12 | 0 | 0 | -1.26444 | 1.53099 | 0 | 0 |
| 9 | -5.539583 | -2.917159 | -8.146660E-08 | 2.567060E-12 | 0 | 0 | 0.356072 | -0.517181 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -22.583 | 0.8 | 0 | 0 | decenter first |
| 4 | 0 | 28.4024031 | -54.26 | 0 | 0 | decenter first |
| 6 | 0 | 2.4751449 | -6.54 | 0 | 0 | decenter first |
| 8 | 0 | -5.3808305 | 6.54 | 0 | 0 | decenter first |
| 10 | 0 | -30.1604607 | -14.54 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.049 to
  0.079 mm (rms diameter).
- Focal length: the patent prints none for this example. 43.92 mm was traced with a ray close to
  the axial ray (in y it is 30.45 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
