# Eyepiece for a head-worn display with a folded prism, 40.2 mm, 40 x 30.5 degrees

- lens: US5940218A/example-4
- source: US5940218A
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 40.22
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
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.25), (0, -15.25), (20, 0), (20, 15.25),
  (20, -15.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.185 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 102.985 | 3.9568279 | 1.5092 / 68.07 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: 491.36, x: 1000000000000000160622113193984 | -13.5990341 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 111.602 | -7.4627829 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 63.706 | -0.2015042 | 1.6619 / 32.68 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: 67.336, x: 82.918 | 7.1448903 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 63.706 | 7.34755 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | 111.602 | 23.9256177 | 1.5092 / 68.07 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | anamorphic asphere | y: 491.36, x: 1000000000000000160622113193984 | 16.8025742 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -23.5452 | -3.124970E-10 | 3.173270E-12 | 0 | 0 | -3.99521 | -0.577359 | 0 | 0 |
| 11 | -0.466346 | -0.453741 | 4.631700E-08 | 1.713660E-12 | 0 | 0 | -0.308474 | -1.22665 | 0 | 0 |
| 17 | 0 | -23.5452 | -3.124970E-10 | 3.173270E-12 | 0 | 0 | -3.99521 | -0.577359 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.923 | 2.81 | 0 | 0 | decenter first |
| 4 | 0 | 8.6473775 | -51.99 | 0 | 0 | decenter first |
| 6 | 0 | -26.9666675 | -25.63 | 0 | 0 | decenter first |
| 8 | 0 | 3.2594748 | -1.95 | 0 | 0 | decenter first |
| 10 | 0 | 24.4908342 | 16.49 | 0 | 0 | decenter first |
| 12 | 0 | -23.4263123 | -16.49 | 0 | 0 | decenter first |
| 14 | 0 | -3.511526 | 1.95 | 0 | 0 | decenter first |
| 16 | 0 | 18.4309441 | 25.63 | 0 | 0 | decenter first |
| 18 | 0 | -21.6796111 | -48.54 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.022 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.024 to
  0.050 mm (rms diameter).
- Focal length: the patent prints none for this example. 40.22 mm was traced with a ray close to
  the axial ray (in y it is 38.05 mm).
- A face that is used more than once has a row for each pass.
- The patent prints surface 9 and surface 3 as the same face, used twice, but with a different
  shape. That is a misprint: with the shape of surface 3 for both, the picture is sharp.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
