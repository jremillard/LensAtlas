# Eyepiece for a head-worn display with a folded prism, 51.9 mm, 30 x 22.7 degrees

- lens: US6014261A/example-7
- source: US6014261A
- example: Example 7, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 51.92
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
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32.888 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -127.238 | 1.546 | 1.7538 / 27.65 | surface 2 in the patent |
| 4 | sphere | 107.965 | 2.643 | 1.6983 / 48.83 | surface 3 in the patent |
| 5 | sphere | 274.646 | 5.1413075 | air | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 229.721 | 15.0875515 | 1.744 / 44.7 | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -109.079, x: -74.156 | -21.230849 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: -145.328, x: -62.397 | -6.8388055 | mirror | mirror inside the prism, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -580.39 | 11.7536402 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | -2.129352 | -2.240293 | -5.377210E-07 | -2.035480E-13 | 0 | 0 | -0.213473 | -2.82206 | 0 | 0 |
| 11 | 0 | 0 | -8.364980E-07 | -4.755210E-10 | 0 | 0 | -0.458634 | -0.508777 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.651 | 15.13 | 0 | 0 | decenter first |
| 6 | 0 | -15.6387983 | -6.9 | 0 | 0 | decenter first |
| 8 | 0 | 21.6618263 | -37.765 | 0 | 0 | decenter first |
| 10 | 0 | 0.2515429 | 8.075 | 0 | 0 | decenter first |
| 12 | 0 | -35.6064964 | 78.17 | 0 | 0 | decenter first |
| 14 | 0 | 25.2896492 | -36.01 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.004 to
  0.010 mm (rms diameter).
- Focal length: the patent prints none for this example. 51.92 mm was traced with a ray close to
  the axial ray (in y it is 50.60 mm).
- A face that is used more than once has a row for each pass.
- Misprint: the patent prints AR = 5.37721 x 10^-7 for surface 6 without a minus sign. With it the
  picture is not sharp. With the minus sign, as in Example 5, it is.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
