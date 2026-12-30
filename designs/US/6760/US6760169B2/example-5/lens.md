# Eyepiece for a head-worn display with a folded prism, 41.9 mm, 30 x 22.72 degrees

- lens: US6760169B2/example-5
- source: US6760169B2
- example: Example 5, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 41.9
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
| 1 | sphere | infinity | 33.527 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -104.851 | -0.6119809 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -54.751, x: -62.006 | -14.3772377 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -104.851 | 24.2807183 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -8201.935, x: 1243.857 | -10.6914631 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 46.674 | -3.0883355 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0.1944 | -1.3614 | 2.443000E-10 | -1.118900E-10 | -2.489200E-16 | 1.908400E-22 | -27.674 | 0.53845 | -4.1468 | 10.048 |
| 9 | 0 | 0 | 9.722700E-08 | 1.224600E-12 | -1.595600E-16 | 6.767700E-21 | 0.85858 | -4.4664 | 1.9991 | 2.2019 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.54 | 7.02 | 0 | 0 | decenter first |
| 4 | 0 | -22.5306939 | 41.19 | 0 | 0 | decenter first |
| 6 | 0 | 17.358045 | -41.19 | 0 | 0 | decenter first |
| 8 | 0 | -37.3495012 | -11.97 | 0 | 0 | decenter first |
| 10 | 0 | 66.8287737 | 34.14 | 0 | 0 | decenter first |
| 12 | 0 | 2.4361726 | -3.1 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.008 to
  0.023 mm (rms diameter).
- Focal length: the patent prints none for this example. 41.9 mm was traced with a ray close to
  the axial ray (in y it is 36.41 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
