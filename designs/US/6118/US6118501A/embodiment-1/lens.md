# Projector lens with shifted and turned lenses, for a tilted-light mirror display

- lens: US6118501A/embodiment-1
- source: US6118501A
- example: embodiment 1
- type: projection
- elements: 7
- surfaces: sphere, even asphere, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projection lens for a small mirror display (a liquid crystal on silicon chip). The light for the
lamp and the light for the picture need different directions, so the display is lit at a slant. To
keep the picture sharp, two or more groups of lenses are shifted and turned a little against each
other. The patent evaluates it backwards, from the screen to the display, and so does this file.
By Minolta, from the patent "Projection display apparatus having predetermined conditions to
correct distortions".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (XDE, YDE, ZDE) and the tilt ADE of the groups in the axes of its
  surface S1, with the light coming in along Z. It counts tilts counterclockwise. The shifts,
  tilts and distances here were calculated from these numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ + A12 r¹², with c =
  1/radius.
- Field (x, y): a point of the screen, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 845 from surface 1.
- Stop: surface 10, diameter 22.718.
- Aperture: 22.718 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 340), (0, -340), (566, 0), (566, 340), (566,
  -340).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.19 | air | plane parallel to the screen |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 53.383 | 1.1 | 1.7545 / 51.57 | surface 2 in the patent |
| 4 | sphere | 29.413 | 13.48 | air | surface 3 in the patent |
| 5 | sphere | 209.287 | 1.557 | 1.4875 / 70.44 | surface 4 in the patent |
| 6 | even asphere | 28.406 | 53.053 | air | surface 5 in the patent |
| 7 | sphere | 87.096 | 4.986 | 1.8195 / 25.842 | surface 6 in the patent |
| 8 | sphere | -450.877 | 45.7191758 | air | surface 7 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 3 | air | stop, surface 8 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -391.745 | 10 | 1.8473 / 25.736 | surface 9 in the patent |
| 13 | sphere | 47.089 | 0.1 | air | surface 10 in the patent |
| 14 | even asphere | 41.324 | 7.106 | 1.5139 / 66.88 | surface 11 in the patent |
| 15 | sphere | -50.378 | 64.7381951 | air | surface 12 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | even asphere | 269.577 | 16.679 | 1.5168 / 65.261 | surface 13 in the patent |
| 18 | even asphere | -51.56 | 0.999519 | air | surface 14 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 90 | 1.5168 / 65.261 | surface 15 in the patent |
| 21 | sphere | infinity | 1.0007388 | air | surface 16 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.983596 | -9.413460E-07 | -3.827690E-09 | 3.618470E-12 | -4.799560E-15 | 0 |
| 14 | 0 | -1.802390E-06 | -8.696630E-09 | 6.503130E-11 | -2.250620E-13 | 2.947460E-16 |
| 17 | 0 | 9.102000E-08 | -3.749010E-10 | 3.190430E-13 | -4.526500E-17 | -1.752220E-20 |
| 18 | 0 | 1.449800E-06 | -1.461710E-10 | 1.248040E-13 | 1.162100E-16 | -4.123380E-20 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 4.551 | 1.916 | 0 | 0 | decenter first |
| 9 | 0 | -0.542695 | -1.916 | 0 | 0 | decenter first |
| 11 | 0 | 2.44 | -0.977 | 0 | 0 | decenter first |
| 16 | 0 | 7.2888259 | -1.85 | 0 | 0 | decenter first |
| 19 | 0 | 0.0000878 | 7.586 | 0 | 0 | decenter first |
| 22 | 0 | -0.0001473 | -2.304 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| theta_i | angle between the light and the normal of the screen, for the ray through the middle of the stop | middle of the screen | 0.2 | deg | 0.1 | printed | table of the conditions, column (1) |
| theta_o | angle between the same ray and the normal of the display | middle of the screen | 10.31 | deg | 0.15 | printed | table of the conditions, column (2) |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The picture on the display measures 38 x 23.4 mm. The patent evaluates points up to 566 mm and
  340 mm from the middle of the screen.
- The plate of 90 mm glass (surfaces 15 and 16 of the patent) is the prism that splits and joins
  the colors.
- Check: light from each of the listed points that fills the stop meets on the image within 0.006
  to 0.069 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
