# Eyepiece for a head-worn display with a folded prism, 28.3 mm, 55 x 42.6 degrees

- lens: US5745295A/example-5
- source: US5745295A
- example: Example 5, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 28.34
- half_field_deg: 33.0
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism whose faces have different curves in x and y, and a small display. The light is
thrown to and fro inside the prism, so the display can sit close to the head. A lens stands
between the eye and the prism. By Olympus, from the patent "Image display apparatus".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 21.3), (0, -21.3), (27.5, 0), (27.5, 21.3),
  (27.5, -21.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20.696 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -82.564 | 1.5 | 1.755 / 27.6 | surface 2 in the patent |
| 4 | sphere | 108.981 | 0.7416746 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | 393.428 | 8.356 | 1.487 / 70.4 | surface 4 in the patent |
| 7 | sphere | -30.366 | -5.9360732 | air | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -129.846, x: -83.68 | -4.0341323 | 1.4922 / 57.5 | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: -77.026, x: -67.502 | -39.7850018 | mirror | mirror inside the prism, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | anamorphic asphere | y: -129.846, x: -83.68 | 9.1810988 | mirror | mirror inside the prism, surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | anamorphic asphere | y: -38.357, x: -31.922 | 3.7786734 | air | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 0 | 6.247280E-07 | -1.269480E-15 | 0 | 0 | -0.382764 | -14.9947 | 0 | 0 |
| 11 | -0.197743 | -0.799083 | 2.912720E-11 | -5.629230E-11 | 0 | 0 | -34.9163 | 0.180724 | 0 | 0 |
| 13 | 0 | 0 | 6.247280E-07 | -1.269480E-15 | 0 | 0 | -0.382764 | -14.9947 | 0 | 0 |
| 15 | -0.840712 | 0.523529 | 3.534100E-08 | 3.639670E-09 | 0 | 0 | -4.65361 | 0.035796 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.676 | 3.42 | 0 | 0 | decenter first |
| 5 | 0 | 4.3524782 | -2.41 | 0 | 0 | decenter first |
| 8 | 0 | -42.0878832 | 18.07 | 0 | 0 | decenter first |
| 10 | 0 | 54.0781793 | -51.46 | 0 | 0 | decenter first |
| 12 | 0 | -36.8493871 | 51.46 | 0 | 0 | decenter first |
| 14 | 0 | 12.4057236 | 43.92 | 0 | 0 | decenter first |
| 16 | 0 | 4.3080696 | -12.87 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.27 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The ray straight ahead through the middle of the pupil meets the image 0.18 mm beside the zero
  point of the image plane as the patent places it. The picture is sharp, so this may be meant:
  the display does not have to be centered on this ray.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.028 to
  0.260 mm (rms diameter).
- Focal length: the patent prints none for this example. 28.34 mm was traced with a ray close to
  the axial ray (in y it is 31.14 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
