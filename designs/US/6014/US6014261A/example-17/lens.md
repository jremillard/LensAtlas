# Eyepiece for a head-worn display with a folded prism, 42.4 mm, 30 x 22.7 degrees

- lens: US6014261A/example-17
- source: US6014261A
- example: Example 17, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 42.39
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
- The patent gives the place of a surface as shift Y from the axis of the pupil, distance Z and
  tilt. Z counts from surface 2, as the text of the example says; only the Z of the image plane
  counts from the pupil. The shifts, tilts and distances here were calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.35), (0, -11.35), (15, 0), (15, 11.35),
  (15, -11.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.316 | air | stop, surface 1 in the patent |
| 2 | sphere | 181.001 | 27.476 | 1.5626 / 63.71 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | -284.969 | -22.4954772 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | 58.299 | -2.6371764 | 1.6319 / 38.59 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | anamorphic asphere | y: 233.704, x: 166.891 | 2.9204331 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | 58.299 | 36.918199 | 1.5626 / 63.71 | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -448.802 | 6.5807538 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 17.325 | -27 | 0 | 0 | decenter first |
| 5 | 0 | -32.5174578 | -44.46 | 0 | 0 | decenter first |
| 7 | 0 | 4.9103012 | 3.36 | 0 | 0 | decenter first |
| 9 | 0 | -4.7472969 | -3.36 | 0 | 0 | decenter first |
| 11 | 0 | 4.5878565 | -23.13 | 0 | 0 | decenter first |
| 13 | 0 | 13.278963 | 5.7 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.078 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.020 to
  0.077 mm (rms diameter).
- Focal length: the patent prints none for this example. 42.39 mm was traced with a ray close to
  the axial ray (in y it is 44.04 mm).
- A face that is used more than once has a row for each pass.
- Misprint: the patent prints the index 1.6319 behind surface 6, the same as before it. This is
  surface 4 again, on the way back into the first glass, so 1.5626 is used. With it the picture is
  sharp.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
