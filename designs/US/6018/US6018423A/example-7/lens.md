# Eyepiece for a head-worn display with a folded prism, 31.5 mm, 45 x 34.5 degrees

- lens: US6018423A/example-7
- source: US6018423A
- example: Example 7, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 31.51
- half_field_deg: 27.4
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 17.25), (0, -17.25), (22.5, 0), (22.5, 17.25),
  (22.5, -17.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.798 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -96.979 | 5.5660868 | 1.755 / 27.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -371.916 | 15.0667603 | 1.7184 / 46.86 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -73.443, x: -69.804 | -22.1944916 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -371.916 | -8.1851679 | 1.755 / 27.6 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -96.979 | 5.56703 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -371.916 | 20.7884477 | 1.7184 / 46.86 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | even asphere | -64 | -2.2869106 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | 0.032998 | -2.035990E-06 | 8.449860E-10 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | -0.017813 | 0.36532 | 2.373140E-10 | 3.610910E-12 | 0 | 0 | -8.04115 | 0.142633 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 35.503 | -19.41 | 0 | 0 | decenter first |
| 4 | 0 | -9.4222719 | 17.77 | 0 | 0 | decenter first |
| 6 | 0 | -56.0251521 | 7.44 | 0 | 0 | decenter first |
| 8 | 0 | 53.6025137 | -7.44 | 0 | 0 | decenter first |
| 10 | 0 | 7.274235 | -17.77 | 0 | 0 | decenter first |
| 12 | 0 | -9.4226042 | 17.77 | 0 | 0 | decenter first |
| 14 | 0 | -34.1399393 | 16.37 | 0 | 0 | decenter first |
| 16 | 0 | -28.9550963 | 28.19 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.03 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.013 to
  0.025 mm (rms diameter).
- Focal length: the patent prints none for this example. 31.51 mm was traced with a ray close to
  the axial ray (in y it is 34.81 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
