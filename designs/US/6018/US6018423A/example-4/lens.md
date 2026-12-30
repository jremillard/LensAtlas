# Eyepiece for a head-worn display with a folded prism, 52.3 mm, 30 x 22.7 degrees

- lens: US6018423A/example-4
- source: US6018423A
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 52.34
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
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35.674 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 25.9756921 | 1.487 / 70.4 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -166.785, x: -129.798 | -21.1907344 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 34.4605374 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 92.827 | 14.1656632 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -3.574565 | 0.644353 | -1.340760E-07 | -6.167610E-13 | 0 | 0 | -0.140999 | -6.05079 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 4.942 | -15.45 | 0 | 0 | decenter first |
| 4 | 0 | -14.756092 | -15.22 | 0 | 0 | decenter first |
| 6 | 0 | 21.0578158 | 15.22 | 0 | 0 | decenter first |
| 8 | 0 | -37.3042484 | 66.25 | 0 | 0 | decenter first |
| 10 | 0 | -17.7498058 | -42.66 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 1.7 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The ray straight ahead through the middle of the pupil meets the image 1.13 mm beside the zero
  point of the image plane as the patent places it. The picture is sharp, so this may be meant:
  the display does not have to be centered on this ray.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.033 to
  0.128 mm (rms diameter).
- Focal length: the patent prints none for this example. 52.34 mm was traced with a ray close to
  the axial ray (in y it is 51.22 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
