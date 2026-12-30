# Eyepiece for a head-worn display with a folded prism, 28.5 mm, 60 x 46.8 degrees

- lens: US5745295A/example-2
- source: US5745295A
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 28.54
- half_field_deg: 35.8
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 23.4), (0, -23.4), (30, 0), (30, 23.4), (30,
  -23.4).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.48 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -149.754 | 6.286 | 1.4957 / 69.45 | surface 2 in the patent |
| 4 | even asphere | -46.283 | -6.4602802 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | anamorphic asphere | y: -175.671, x: -117.764 | 3.4010252 | 1.4922 / 57.5 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | anamorphic asphere | y: -70.668, x: -70.32 | -21.4583656 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | anamorphic asphere | y: -175.671, x: -117.764 | 10.272276 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -95.783 | 4.5147247 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.07662 | 6.145110E-07 | 1.011830E-09 | -1.986550E-13 | 1.628090E-16 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 0 | 2.554020E-07 | -3.749330E-18 | 0 | 0 | 0.0764917 | 110.963 | 0 | 0 |
| 8 | 0.725837 | 0.368755 | -1.662380E-08 | -1.458720E-11 | 0 | 0 | -0.63434 | 0.563345 | 0 | 0 |
| 10 | 0 | 0 | 2.554020E-07 | -3.749330E-18 | 0 | 0 | 0.0764917 | 110.963 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 18.881 | -5.2 | 0 | 0 | decenter first |
| 5 | 0 | -32.5772796 | 25.19 | 0 | 0 | decenter first |
| 7 | 0 | 26.9993075 | -44.87 | 0 | 0 | decenter first |
| 9 | 0 | -16.735236 | 44.87 | 0 | 0 | decenter first |
| 11 | 0 | -5.6146279 | 49.77 | 0 | 0 | decenter first |
| 13 | 0 | -0.8962242 | -5.52 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.031 to
  0.078 mm (rms diameter).
- Focal length: the patent prints none for this example. 28.54 mm was traced with a ray close to
  the axial ray (in y it is 29.93 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
