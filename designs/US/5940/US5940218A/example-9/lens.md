# Eyepiece for a head-worn display with a folded prism, 34.4 mm, 52 x 40.2 degrees

- lens: US5940218A/example-9
- source: US5940218A
- example: Example 9, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 34.36
- half_field_deg: 31.4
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.1), (0, -20.1), (26, 0), (26, 20.1), (26,
  -20.1).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.327 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 104.277 | 2.987 | 1.62 / 60.3 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -977.974 | 12.3670535 | 1.7201 / 46.7 | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: 731.548, x: 1000000000000000160622113193984 | -18.3181114 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 45.954 | 4.8221329 | 1.755 / 27.6 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: 99.662, x: 114.27 | 7.3159036 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 45.954 | 25.6600328 | 1.7201 / 46.7 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | anamorphic asphere | y: 731.548, x: 1000000000000000160622113193984 | 17.859748 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 0 | -1.007060E-08 | -3.297300E-11 | 0 | 0 | -1.9345 | -1.41996 | 0 | 0 |
| 11 | -0.71734 | -0.894536 | 6.527290E-08 | -3.700880E-11 | 0 | 0 | 0.224738 | -0.957649 | 0 | 0 |
| 15 | 0 | 0 | -1.007060E-08 | -3.297300E-11 | 0 | 0 | -1.9345 | -1.41996 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 6.005 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 6.773 | 3 | 0 | 0 | decenter first |
| 6 | 0 | -9.3645923 | -48.59 | 0 | 0 | decenter first |
| 8 | 0 | -20.0066969 | -28.6 | 0 | 0 | decenter first |
| 10 | 0 | 33.6881902 | 20.56 | 0 | 0 | decenter first |
| 12 | 0 | -33.2358944 | -20.56 | 0 | 0 | decenter first |
| 14 | 0 | 8.7968085 | 28.6 | 0 | 0 | decenter first |
| 16 | 0 | -13.6543075 | -25.08 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 2.5 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The ray straight ahead through the middle of the pupil meets the image 1.64 mm beside the zero
  point of the image plane as the patent places it. The picture is sharp, so this may be meant:
  the display does not have to be centered on this ray.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.012 to
  0.114 mm (rms diameter).
- Focal length: the patent prints none for this example. 34.36 mm was traced with a ray close to
  the axial ray (in y it is 31.29 mm).
- A face that is used more than once has a row for each pass.
- The patent prints surface 7 and surface 5 as the same face, used twice, but with a different
  place. That is a misprint: with the place of surface 5 for both, the picture is sharp.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
