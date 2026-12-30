# Eyepiece for a head-worn display with a folded prism, 59.5 mm, 30 x 22.7 degrees

- lens: US6014261A/example-12
- source: US6014261A
- example: Example 12, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 59.48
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
- The patent gives the place of a surface as shift Y, distance Z and tilt. As the text of the
  example says, they count from surface 2 and its tilted axis; only the image plane is given from
  the pupil and its axis. The shifts, tilts and distances here were calculated from these numbers.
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
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.695 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 84.793 | 39.013 | 1.744 / 44.7 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -862.801, x: -257.918 | -21.9649929 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 147.7 | -3.3491933 | 1.7374 / 28.35 | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 663.675 | 4.1585817 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 147.7 | -15.7363811 | 1.744 / 44.7 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 126.331 | 20.0552769 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -58.426803 | -316.231372 | -8.677440E-09 | 5.196600E-22 | 0 | 0 | -1.50396 | 2177.09 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -8.729 | 13.34 | 0 | 0 | decenter first |
| 4 | 0 | 1.554 | -51.16 | 0 | 0 | decenter first |
| 6 | 0 | -8.2491885 | 5.58 | 0 | 0 | decenter first |
| 8 | 0 | 45.9472863 | 1.01 | 0 | 0 | decenter first |
| 10 | 0 | -45.8811117 | -1.01 | 0 | 0 | decenter first |
| 12 | 0 | -42.4333345 | 46.86 | 0 | 0 | decenter first |
| 14 | 0 | 39.2356352 | -29.84 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.035 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.012 to
  0.082 mm (rms diameter).
- Focal length: the patent prints none for this example. 59.48 mm was traced with a ray close to
  the axial ray (in y it is 52.77 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
