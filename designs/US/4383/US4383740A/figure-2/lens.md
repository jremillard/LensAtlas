# Flight simulator display with tilted mirrors, figure 2, 43 x 55 degrees

- lens: US4383740A/figure-2
- source: US4383740A
- example: Figure 2
- type: viewing system, mirrors
- elements: 5
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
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
reflection. This version has a spherical eyepiece mirror, an aspheric fold mirror, an ellipsoid as
projection mirror and a half mirror that is slightly bent. The designer preferred it to figure 1,
because it is smaller (9 by 13 feet) and has less color error. By Rediffusion.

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number of the acrylic lens are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 152.4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, -20), (20, 0), (20, 20), (20, -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, sphere with the radius -1033.78.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1604.4164 | air | stop, middle of the eye area |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -1693.3418 | -688.721 | mirror | eyepiece mirror |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 802.921366 | mirror | beam splitter |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -10044.4486626 | 1947.2503515 | mirror | fold mirror |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | 2623.6823485 | 2676.8030649 | mirror | projection mirror |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -467.9696 | -177.8 | 1.4918 / 57.4 | field lens |
| 12 | sphere | -1536.0904 | -43.9858095 | air | field lens |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | -1033.78 |  |  | tube face, image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 4.384568E-10 | -4.376351E-15 | 1.703185E-20 |
| 9 | -0.011783 | 0 | 6.394440E-20 | -7.998638E-27 |

| term | surface 5 |
|---|---|
| K | 0 |
| x^0 y^2 | -1.417720E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.8448 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -7.112 | -34 | 0 | 0 | decenter first |
| 6 | 0 | 627.3212304 | 96 | 0 | 0 | decenter first |
| 8 | 0 | -607.9183748 | -166.02 | 0 | 0 | decenter first |
| 10 | 0 | -573.1259811 | 118.46 | 0 | 0 | decenter first |
| 13 | 0 | 15.6743168 | -5.68 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| tube_y | where the light of the middle of the field meets the tube, Y measured from the eye | field (0, 0), middle of the pupil | 1766.5 | mm | 40 | printed | table, place of the CRT face |
| tube_z | where the light of the middle of the field meets the tube, Z measured from the eye | field (0, 0), middle of the pupil | 1304.7 | mm | 40 | printed | table, place of the CRT face |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: the last coefficient of the projection mirror, C, is printed as 5.45572 x 10^-17. It
  has lost its minus sign. In figure 1 C also has the sign opposite to the curvature. With the
  minus sign the picture is almost three times sharper.
- The patent prints inches. All lengths and coefficients are changed to mm here.
- The system is traced from the eye to the tube. The real light runs the other way. In the patent
  the light passes the half mirror on its way to the eye; that pass changes nothing and is left
  out.
- The patent names acrylic plastic as the best material for the field lens and prints no index.
  1.4918 / 57.4 is taken.
- The signs of the radii are not all printed. They follow from the drawing in words (concave
  mirrors, which side of the lens is hollow) and from tracing.
- Traced, light through an eye area 150 mm wide meets on the tube within 2 to 6 mm (rms diameter).
  That is coarse, but the area is large enough for both eyes and for moving the head.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- Field: the text prints about 43 degrees horizontally and 55 degrees vertically. The points used
  here reach 20 degrees, because further out some rays miss the mirrors.
