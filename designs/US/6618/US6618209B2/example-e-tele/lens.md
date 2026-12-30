# Zoom viewfinder with two mirrors that change shape, telephoto end, example E

- lens: US6618209B2/example-e-tele
- source: US6618209B2
- example: example E, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 8.7
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom viewfinder of the Galilean kind for a camera, by Olympus. A concave doublet in front and a
convex doublet at the eye stand still. Two mirrors between them fold the light like a Z. One is
flat while the other is curved, and this changes the magnification. This file has the finder at
the telephoto end.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and a tilt in the axes of surface 1. The
  shifts, tilts and distances here were calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are taken as those of the d line (587.56 nm). The patent does not name the
  line.

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 12.
- Aperture: 5.25 mm diameter at the stop.
- Fields, field angle in deg as (x, y): (0, 0), (0, 5.25), (0, -5.25), (6.98, 0), (6.98, 5.25),
  (6.98, -5.25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -30 | 3 | 1.5168 / 64.1 | surface 1 in the patent |
| 2 | sphere | -19.75 | 1.3 | 1.6727 / 32.2 | surface 2 in the patent |
| 3 | sphere | 30 | 10.709 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -70, x: -60.622 | -17.9341734 | mirror | mirror that changes its shape, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 7.794575 | mirror | mirror that changes its shape, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 100 | 4 | 1.5168 / 64.1 | surface 6 in the patent |
| 10 | sphere | -20 | 1 | 1.6727 / 32.2 | surface 7 in the patent |
| 11 | sphere | -120 | 2 | air | surface 8 in the patent |
| 12 | sphere | infinity | 0 | air | stop, surface 9 in the patent |
| 13 | sphere | infinity |  |  | place of the eye |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 6 | 0 | -10.3540996 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -4.5002 | 30 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | angular magnification, mean of x and y: tangent of the angle at the eye over the tangent in front | middle of the field | 0.6 |  | 0.045 | printed | text, description of example E |

## Printed but not compared

- Aberrations: only as curves in figures.

## Notes

- Check: the angular magnification from the rays is 0.580 in x and 0.676 in y, printed is 0.6. The
  light at the eye has 0.2 dioptres in x and 4.6 dioptres in y, counted positive where it
  converges. So the eye sees the picture with astigmatism. Other signs of the mirror shapes or x
  and y exchanged make it worse, so the numbers stand here as printed.
- The printed half field is 8.7 degrees. It is taken as the corner of a picture of 4 by 3. The
  stop is the pupil of the eye.
- The curved mirrors are printed as toric surfaces (XTR) with two radii. They are written here as
  anamorphic surfaces without further terms; at these radii the difference is far below a
  wavelength.
- The light stays in air at the mirrors.
- The mirrors change their shapes. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-e-wide, example-e-tele. They are the same lens.
- A positive tilt of the patent turns the z axis towards -y, as here.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
