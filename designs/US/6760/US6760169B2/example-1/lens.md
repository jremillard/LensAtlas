# Eyepiece for a head-worn display with a folded prism, 40.9 mm, 30 x 22.72 degrees

- lens: US6760169B2/example-1
- source: US6760169B2
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 40.92
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism in front of the eye, and a small display above it. The light is thrown to and fro
inside the prism. The faces next to the eye can be flat, so that the user can look through the
prism at the world as well. By Olympus, from the patent "Prism optical element, image observation
apparatus and image display apparatus".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.36), (0, -11.36), (15, 0), (15, 11.36),
  (15, -11.36).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 37.091 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | infinity | 13.8289836 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -142.541, x: -122.057 | -18.9270209 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | infinity | 16.3617498 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -3.9090961 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: 47.391, x: 86.005 | -4.6312838 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 3 | 0 | 1.159900E-13 | 4.493000E-16 |
| 7 | 0 | 1.159900E-13 | 4.493000E-16 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.2658 | -5.4587 | -5.090000E-10 | 3.052800E-10 | 6.260000E-13 | 4.943400E-15 | -11.948 | 0.23791 | 0.48713 | 0.33074 |
| 11 | -0.1607 | 1.991 | 1.169400E-07 | -2.205200E-10 | -1.841000E-11 | -4.207600E-14 | -6.2804 | -4.071 | 0.42066 | 0.51697 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 18.114 | -4.44 | 0 | 0 | decenter first |
| 4 | 0 | -16.1921654 | 22.23 | 0 | 0 | decenter first |
| 6 | 0 | 9.7567868 | -22.23 | 0 | 0 | decenter first |
| 8 | 0 | -1.2704589 | 0 | 0 | 0 | decenter first |
| 10 | 0 | 23.4790849 | 59.6 | 0 | 0 | decenter first |
| 12 | 0 | -8.6508732 | -29.53 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.086 to
  0.205 mm (rms diameter).
- Focal length: the patent prints none for this example. 40.92 mm was traced with a ray close to
  the axial ray (in y it is 38.74 mm).
- A face that is used more than once has a row for each pass.
- Sharpness: the lens is probably made for a picture 1 m in front of the eye. With it the spots
  measure 0.062 mm on average, with an object at infinity 0.131 mm. The patent does not print an
  object distance.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
