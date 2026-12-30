# Viewfinder with a mirror that changes shape for focusing, object at 1 m, example F

- lens: US6618209B2/example-f-near
- source: US6618209B2
- example: example F, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 20.0
- wavelength_um: 0.58756
- reading: AI

## Description

A viewfinder of the Galilean kind for a camera, by Olympus. A concave doublet stands in front and
a convex doublet at the eye. Two mirrors between them fold the light like a Z. The first one bends
to focus on near objects, the second one is fixed. This file has the finder for an object at 1 m.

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
- Aperture: 6 mm diameter at the stop.
- Fields, field angle in deg as (x, y): (0, 0), (0, 12.32), (0, -12.32), (16.23, 0), (16.23,
  12.32), (16.23, -12.32).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -30 | 3 | 1.5168 / 64.1 | surface 1 in the patent |
| 2 | sphere | -19.75 | 1.3 | 1.6727 / 32.2 | surface 2 in the patent |
| 3 | sphere | 30 | 10 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -400, x: -346.4 | -17.320254 | mirror | mirror that changes its shape, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 7.7942286 | mirror | fixed mirror, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 50 | 4 | 1.5168 / 64.1 | surface 6 in the patent |
| 10 | sphere | -20 | 1 | 1.6727 / 32.2 | surface 7 in the patent |
| 11 | sphere | -60 | 2 | air | surface 8 in the patent |
| 12 | sphere | infinity | 0 | air | stop, surface 9 in the patent |
| 13 | sphere | infinity |  |  | place of the eye |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 6 | 0 | -9.99956 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -4.5 | 30 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | angular magnification, mean of x and y: tangent of the angle at the eye over the tangent in front | middle of the field | 0.34 |  | 0.022 | printed | text, description of example F |

## Printed but not compared

- Aberrations: only as curves in figures.

## Notes

- Check: the angular magnification from the rays is 0.352 in x and 0.356 in y, printed is 0.34.
  The light at the eye has -1.3 dioptres in x and -1.1 dioptres in y, counted positive where it
  converges.
- The printed half field is 20 degrees. It is taken as the corner of a picture of 4 by 3. The stop
  is the pupil of the eye.
- The curved mirrors are printed as toric surfaces (XTR) with two radii. They are written here as
  anamorphic surfaces without further terms; at these radii the difference is far below a
  wavelength.
- The light stays in air at the mirrors.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-f, example-f-near. They are the same lens.
- A positive tilt of the patent turns the z axis towards -y, as here.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
