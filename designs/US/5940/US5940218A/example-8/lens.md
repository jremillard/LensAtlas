# Eyepiece for a head-worn display with a folded prism, 30.6 mm, 50 x 38.5 degrees

- lens: US5940218A/example-8
- source: US5940218A
- example: Example 8, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 30.63
- half_field_deg: 30.2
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 19.25), (0, -19.25), (25, 0), (25, 19.25),
  (25, -19.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24.28 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 106.771 | 6.305256 | 1.487 / 70.4 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -43.532 | 1.8888106 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -49.54 | -4.5669403 | 1.62 / 60.3 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -344.333, x: -221.534 | -25.4142591 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: 134.853, x: 111.312 | 27.5074532 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | anamorphic asphere | y: -344.333, x: -221.534 | 12.2145519 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 0 | -29.506325 | -6.627190E-09 | 8.799900E-12 | 0 | 0 | 0.3146 | -0.608616 | 0 | 0 |
| 11 | -5.058892 | -2.228243 | 1.037820E-09 | -5.437720E-13 | 0 | 0 | -4.95485 | 1.6409 | 0 | 0 |
| 13 | 0 | -29.506325 | -6.627190E-09 | 8.799900E-12 | 0 | 0 | 0.3146 | -0.608616 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -5.86 | 5.48 | 0 | 0 | decenter first |
| 4 | 0 | 13.6605755 | -4.46 | 0 | 0 | decenter first |
| 6 | 0 | -2.2757371 | 2.97 | 0 | 0 | decenter first |
| 8 | 0 | 11.9551984 | -51.6 | 0 | 0 | decenter first |
| 10 | 0 | -12.5141585 | -12.39 | 0 | 0 | decenter first |
| 12 | 0 | 6.7696935 | 12.39 | 0 | 0 | decenter first |
| 14 | 0 | -35.3563863 | -30.33 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.025 to
  0.054 mm (rms diameter).
- Focal length: the patent prints none for this example. 30.63 mm was traced with a ray close to
  the axial ray (in y it is 31.40 mm).
- A face that is used more than once has a row for each pass.
- The patent prints surface 5 and surface 7 as the same face, used twice, but with a different
  place. That is a misprint: with the place of surface 7 for both, the picture is sharp.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
