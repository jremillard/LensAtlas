# Eyepiece for a head-worn display with a folded prism, 46.2 mm, 30 x 22.7 degrees

- lens: US6014261A/example-3
- source: US6014261A
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 46.24
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

A block of glass or plastic with tilted faces and mirrors in front of the eye, and a small display
above it. By Olympus, from the patent "Optical system and optical apparatus".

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
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | air | stop, surface 1 in the patent |
| 2 | sphere | infinity | 18 | 1.5163 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | anamorphic asphere | y: -115.406, x: -88.703 | -19.5139065 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | -430.703 | 7.2345912 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | 30.78 | 13.7418318 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.873733 | -2.807444 | -3.660940E-08 | 2.091210E-14 | 0 | 0 | 1.20229 | 24.6366 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 5 | 0 | -1.7990774 | 11.63 | 0 | 0 | decenter first |
| 7 | 0 | -19.4638525 | 57.65 | 0 | 0 | decenter first |
| 9 | 0 | 6.052623 | -46.45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.033 to
  0.107 mm (rms diameter).
- Focal length: the patent prints none for this example. 46.24 mm was traced with a ray close to
  the axial ray (in y it is 48.08 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- Misprint: the table prints AR a second time where BP must stand, after AP. The second number is
  used as BP.
