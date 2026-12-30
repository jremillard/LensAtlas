# Flight simulator display with tilted mirrors, figure 6, 43 x 55 degrees

- lens: US4383740A/figure-6
- source: US4383740A
- example: Figure 6
- type: viewing system, mirrors
- elements: 5
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 27.2
- wavelength_um: 0.58756
- reading: AI

## Description

A display for flight simulators. It shows the pilot the picture of a television tube far away, as
if through a window, 43 by 55 degrees large. A big hollow mirror stands before the pilot, and a
second one throws a picture of the tube into its focal plane. The mirrors are tilted, so that all
fits beside the window, and the light passes a half mirror only once for transmission and once for
reflection. This version has only spherical mirrors, a bent fold mirror and a flat half mirror. No
corner of the picture is cut off. By Rediffusion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives Y, Z and the tilt of each part in inches and degrees, measured from the middle
  of the eye area. A positive tilt turns the part from the z axis towards +y. The shifts, tilts
  and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The only term is that of the cylinder of the patent, y² divided by twice its
  printed radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number of the acrylic lens are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 152.4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, -20), (20, 0), (20, 20), (20, -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, sphere with the radius 1033.78.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1449.832 | air | stop, middle of the eye area |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -1524 | -1148.6297142 | mirror | eyepiece mirror |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 703.813581 | mirror | fold mirror |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 774.6687678 | air | beam splitter, passes through |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -1905 | -877.4316223 | mirror | projection mirror |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 657.0646399 | mirror | beam splitter |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -439.42 | -149.86 | 1.4918 / 57.4 | field lens |
| 14 | sphere | -1082.04 | -84.120749 | air | field lens |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | 1033.78 |  |  | tube face, image |

Materials are index / Abbe number.

| term | surface 5 |
|---|---|
| K | 0 |
| x^0 y^2 | -3.302859E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 12.5 | 0 | 0 | decenter first |
| 4 | 0 | 258.1440734 | -17.5 | 0 | 0 | decenter first |
| 6 | 0 | 409.0993511 | -58 | 0 | 0 | decenter first |
| 8 | 0 | -412.037094 | 28 | 0 | 0 | decenter first |
| 10 | 0 | 0.1222032 | -28 | 0 | 0 | decenter first |
| 12 | 0 | 327.3888417 | 134.32 | 0 | 0 | decenter first |
| 15 | 0 | 50.9630124 | -8.23 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| tube_y | where the light of the middle of the field meets the tube, Y measured from the eye | field (0, 0), middle of the pupil | 1941.6 | mm | 40 | printed | table, place of the CRT face |
| tube_z | where the light of the middle of the field meets the tube, Z measured from the eye | field (0, 0), middle of the pupil | 1029.7 | mm | 40 | printed | table, place of the CRT face |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: the Y of the fold mirror is printed as 17.91 inches. The printed tilts and all other
  points give 19.6 to 19.8 inches, so two digits have changed places: 19.71 is taken. The result
  hardly depends on it.
- The patent prints inches. All lengths and coefficients are changed to mm here.
- The system is traced from the eye to the tube. The real light runs the other way.
- The patent names acrylic plastic as the best material for the field lens and prints no index.
  1.4918 / 57.4 is taken.
- The signs of the radii are not all printed. They follow from the drawing in words (concave
  mirrors, which side of the lens is hollow) and from tracing.
- Traced, light through an eye area 150 mm wide meets on the tube within 7 to 14 mm (rms
  diameter). That is coarse, but the area is large enough for both eyes and for moving the head.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- Field: the text prints about 43 degrees horizontally and 55 degrees vertically. The points used
  here reach 20 degrees, because further out some rays miss the mirrors.
