# Eyepiece for a head-worn display with a folded prism, 38.7 mm, 30 x 22.72 degrees

- lens: US6760169B2/example-4
- source: US6760169B2
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 38.7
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
| 1 | sphere | infinity | 32.396 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -242.348, x: -159.768 | 18.5728714 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -119.562, x: -98.451 | -15.408187 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -242.348, x: -159.768 | 13.873283 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -179.007, x: -231.111 | -3.4686445 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: 72.293, x: 39.167 | -10.5212787 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 4.7358 | 12.1104 | -2.571900E-10 | -4.979200E-12 | 8.869500E-13 | 6.719100E-20 | -18.15 | -4.7838 | -1.2978 | -7.1284 |
| 5 | 0.7866 | -0.1186 | -1.696900E-09 | -6.226600E-11 | 8.545900E-16 | 8.099800E-16 | -1.8331 | -0.49789 | -2.3604 | -0.9645 |
| 7 | 4.7358 | 12.1104 | -2.571900E-10 | -4.979200E-12 | 8.869500E-13 | 6.719100E-20 | -18.15 | -4.7838 | -1.2978 | -7.1284 |
| 9 | -72.7188 | 2.2288 | 6.191200E-08 | -9.447000E-13 | 2.806400E-15 | 2.006900E-18 | 0.020705 | 6.7667 | -5.5003 | -4.0534 |
| 11 | -7.8305 | -1.0213 | -7.540400E-07 | -5.851000E-10 | 5.834500E-13 | 1.529100E-15 | -0.12077 | 0.021174 | 0.2922 | -1.4519 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.082 | 3.86 | 0 | 0 | decenter first |
| 4 | 0 | 23.3703178 | 7.4 | 0 | 0 | decenter first |
| 6 | 0 | -25.5677742 | -7.4 | 0 | 0 | decenter first |
| 8 | 0 | 23.7257536 | -5.6 | 0 | 0 | decenter first |
| 10 | 0 | 14.6210638 | 43.98 | 0 | 0 | decenter first |
| 12 | 0 | -8.8119501 | -22.88 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.109 to
  0.122 mm (rms diameter).
- Focal length: the patent prints none for this example. 38.7 mm was traced with a ray close to
  the axial ray (in y it is 35.38 mm).
- A face that is used more than once has a row for each pass.
- Sharpness: the lens is probably made for a picture 1 m in front of the eye. With it the spots
  measure 0.017 mm on average, with an object at infinity 0.114 mm. The patent does not print an
  object distance.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
