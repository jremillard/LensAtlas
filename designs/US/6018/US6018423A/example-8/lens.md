# Eyepiece for a head-worn display with a folded prism, 35.4 mm, 40 x 30.5 degrees

- lens: US6018423A/example-8
- source: US6018423A
- example: Example 8, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 35.4
- half_field_deg: 24.5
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
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.25), (0, -15.25), (20, 0), (20, 15.25),
  (20, -15.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5.434 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -67.198 | 12.671 | 1.487 / 70.4 | surface 2 in the patent |
| 4 | sphere | -55.775 | -40.314821 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | -108.28 | 10.8180107 | 1.7095 / 47.7 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | anamorphic asphere | y: -81.008, x: -76.504 | -20.7920443 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | -108.28 | 38.3170499 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -168.22 | -1.0664296 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 0.2904 | 0.596647 | 6.598000E-08 | 7.206210E-12 | 0 | 0 | -0.0350833 | -0.148558 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -28.84 | 62.14 | 0 | 0 | decenter first |
| 5 | 0 | 59.4918896 | -82.98 | 0 | 0 | decenter first |
| 7 | 0 | -51.4131875 | 11.43 | 0 | 0 | decenter first |
| 9 | 0 | 48.2497264 | -11.43 | 0 | 0 | decenter first |
| 11 | 0 | -44.5406113 | 54.45 | 0 | 0 | decenter first |
| 13 | 0 | -48.4391384 | 6.58 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.022 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.078 to
  0.139 mm (rms diameter).
- Focal length: the patent prints none for this example. 35.4 mm was traced with a ray close to
  the axial ray (in y it is 37.70 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
