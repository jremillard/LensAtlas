# Flight simulator display with tilted mirrors, figure 1, 43 x 55 degrees

- lens: US4383740A/figure-1
- source: US4383740A
- example: Figure 1
- type: viewing system, mirrors
- elements: 4
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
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
reflection. This version has a 'potato chip' eyepiece mirror with two different curvatures and an
ellipsoid as projection mirror. It is 17 by 14 feet large. By Rediffusion.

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number of the acrylic lens are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 152.4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, -20), (20, 0), (20, 20), (20, -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 12, sphere with the radius -1033.78.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1636.8776 | air | stop, middle of the eye area |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -1649.3506494, x: -1699.8676245 | -766.7827258 | mirror | eyepiece mirror |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 4442.478537 | mirror | beam splitter |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -3754.1476681 | -3063.8578059 | mirror | projection mirror |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -699.9986 | -281.94 | 1.4918 / 57.4 | field lens |
| 10 | sphere | -8862.3394 | -99.0577733 | air | field lens |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -1033.78 |  |  | tube face, image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 7 | -0.016378 | -5.514999E-21 | 4.708736E-28 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.009205 | -0.12936 | 8.175839E-15 | 0 | 0 | 0 | -0.0184464 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -200.1012 | 7.05 | 0 | 0 | decenter first |
| 4 | 0 | 106.7972205 | -38.3 | 0 | 0 | decenter first |
| 6 | 0 | -1413.3904399 | 22.26 | 0 | 0 | decenter first |
| 8 | 0 | 552.7378258 | -65.04 | 0 | 0 | decenter first |
| 11 | 0 | 0.000372 | 12.44 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| tube_y | where the light of the middle of the field meets the tube, Y measured from the eye | field (0, 0), middle of the pupil | 797.2 | mm | 40 | printed | table, place of the CRT face |
| tube_z | where the light of the middle of the field meets the tube, Z measured from the eye | field (0, 0), middle of the pupil | 2202.7 | mm | 40 | printed | table, place of the CRT face |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints inches. All lengths and coefficients are changed to mm here.
- The system is traced from the eye to the tube. The real light runs the other way. In the patent
  the light passes the half mirror on its way to the eye; that pass changes nothing and is left
  out.
- The patent names acrylic plastic as the best material for the field lens and prints no index.
  1.4918 / 57.4 is taken.
- The signs of the radii are not all printed. They follow from the drawing in words (concave
  mirrors, which side of the lens is hollow) and from tracing.
- Traced, light through an eye area 150 mm wide meets on the tube within 4 to 14 mm (rms
  diameter). That is coarse, but the area is large enough for both eyes and for moving the head.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- Field: the text prints about 43 degrees horizontally and 55 degrees vertically. The points used
  here reach 20 degrees, because further out some rays miss the mirrors.
