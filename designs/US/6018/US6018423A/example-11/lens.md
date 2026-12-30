# Eyepiece for a head-worn display with a folded prism, 58.2 mm, 30 x 22.7 degrees

- lens: US6018423A/example-11
- source: US6018423A
- example: Example 11, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 58.18
- half_field_deg: 18.5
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.35), (0, -11.35), (15, 0), (15, 11.35),
  (15, -11.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 123.041 | 6.5 | 1.594 / 61.72 | surface 2 in the patent |
| 4 | sphere | -594.632 | 4.5039788 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | 239.449 | 26.7778758 | 1.487 / 70.4 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | anamorphic asphere | y: -408.357, x: -239.896 | -23.2820997 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | 239.449 | 10.6743726 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | 35.931 | 15.4354337 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 29.562822 | -59.547081 | 2.289885E-07 | 8.517730E-11 | 0 | 0 | -0.538645 | -0.20468 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -24.8 | -5.787 | 0 | 0 | decenter first |
| 5 | 0 | 17.4242634 | -8.433 | 0 | 0 | decenter first |
| 7 | 0 | -12.141904 | -13.25 | 0 | 0 | decenter first |
| 9 | 0 | 17.9561771 | 13.25 | 0 | 0 | decenter first |
| 11 | 0 | -33.5511325 | 45.58 | 0 | 0 | decenter first |
| 13 | 0 | 8.6516992 | -24.9 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.034 to
  0.164 mm (rms diameter).
- Focal length: the patent prints none for this example. 58.18 mm was traced with a ray close to
  the axial ray (in y it is 52.50 mm).
- A face that is used more than once has a row for each pass.
- The patent prints surface 6 and surface 4 as the same face, used twice, but with a different
  place. That is a misprint: with the place of surface 4 for both, the picture is sharp.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
