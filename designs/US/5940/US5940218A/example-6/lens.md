# Eyepiece for a head-worn display with a folded prism, 35.2 mm, 48 x 36.9 degrees

- lens: US5940218A/example-6
- source: US5940218A
- example: Example 6, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 35.17
- half_field_deg: 29.1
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 18.45), (0, -18.45), (24, 0), (24, 18.45),
  (24, -18.45).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.116 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 108.105 | 6.830851 | 1.5779 / 60.23 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: 1676.967, x: infinity | -20.3286006 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 49.089 | 3.8569222 | 1.6619 / 32.68 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: 97.125, x: 100.373 | 7.8925204 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 49.089 | 30.193819 | 1.5779 / 60.23 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | anamorphic asphere | y: 1676.967, x: infinity | 16.8262728 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -1.135218 | -1.856400E-10 | -2.954050E-13 | 0 | 0 | -8.1079 | -2.4482 | 0 | 0 |
| 9 | -0.739895 | -0.514166 | 5.540150E-08 | -5.221150E-12 | 0 | 0 | 0.0988859 | 0.121884 | 0 | 0 |
| 13 | 0 | -1.135218 | -1.856400E-10 | -2.954050E-13 | 0 | 0 | -8.1079 | -2.4482 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.027 | 3.83 | 0 | 0 | decenter first |
| 4 | 0 | 5.6949949 | -52.39 | 0 | 0 | decenter first |
| 6 | 0 | -26.2658681 | -27.64 | 0 | 0 | decenter first |
| 8 | 0 | 34.785102 | 19.36 | 0 | 0 | decenter first |
| 10 | 0 | -34.0967343 | -19.36 | 0 | 0 | decenter first |
| 12 | 0 | 13.8376704 | 27.64 | 0 | 0 | decenter first |
| 14 | 0 | -21.192282 | -30.25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.37 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The ray straight ahead through the middle of the pupil meets the image 0.25 mm beside the zero
  point of the image plane as the patent places it. The picture is sharp, so this may be meant:
  the display does not have to be centered on this ray.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.017 to
  0.053 mm (rms diameter).
- Focal length: the patent prints none for this example. 35.17 mm was traced with a ray close to
  the axial ray (in y it is 33.12 mm).
- A face that is used more than once has a row for each pass.
- Misprint: the patent prints AP = 98.8859 for surface 5. With it the picture is not sharp. With
  0.0988859 it is, and so this is used. A lost factor 10^-3 is the likely cause.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
