# Projector lens with shifted and turned lenses, for a tilted-light mirror display

- lens: US6118501A/embodiment-3
- source: US6118501A
- example: embodiment 3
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
- Stop: surface 11, diameter 34.624.
- Aperture: 34.624 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 340), (0, -340), (566, 0), (566, 340), (566,
  -340).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.1 | air | plane parallel to the screen |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 64.918 | 1.6 | 1.7545 / 51.57 | surface 2 in the patent |
| 4 | sphere | 37.73 | 14.893 | air | surface 3 in the patent |
| 5 | sphere | 119.934 | 7.302 | 1.4875 / 70.44 | surface 4 in the patent |
| 6 | even asphere | 31.045 | 153.3972778 | air | surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | 60.731 | 8.37 | 1.6723 / 28.247 | surface 6 in the patent |
| 9 | sphere | -1247.768 | 19.2303976 | air | surface 7 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 3 | air | stop, surface 8 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -99.624 | 15 | 1.8068 / 25.248 | surface 9 in the patent |
| 14 | sphere | 49.796 | 0.1 | air | surface 10 in the patent |
| 15 | even asphere | 45.425 | 14.079 | 1.5502 / 63.013 | surface 11 in the patent |
| 16 | sphere | -69.877 | 0.0998112 | air | surface 12 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | 138.42 | 8.985 | 1.5168 / 65.261 | surface 13 in the patent |
| 19 | sphere | -830.085 | 110.0003531 | air | surface 14 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | 77.998 | 5.252 | 1.4875 / 70.44 | surface 15 in the patent |
| 22 | sphere | infinity | 0.9994766 | air | surface 16 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.8 | -6.882370E-07 | -8.360110E-10 | -1.711820E-14 | -5.145610E-16 | 0 |
| 15 | 0 | -1.463040E-06 | -1.793490E-09 | 9.270930E-12 | -2.014690E-14 | 1.638260E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 10.734 | -1.192 | 0 | 0 | decenter first |
| 7 | 0 | -16.7317205 | 0.766 | 0 | 0 | decenter first |
| 10 | 0 | 2.1028482 | 0.426 | 0 | 0 | decenter first |
| 12 | 0 | -2.027 | -0.572 | 0 | 0 | decenter first |
| 17 | 0 | 22.2728161 | 3.941 | 0 | 0 | decenter first |
| 20 | 0 | -10.0009591 | 3.391 | 0 | 0 | decenter first |
| 23 | 0 | -0.0001351 | 1.465 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| theta_i | angle between the light and the normal of the screen, for the ray through the middle of the stop | middle of the screen | 0.577 | deg | 0.1 | printed | table of the conditions, column (1) |
| theta_o | angle between the same ray and the normal of the display | middle of the screen | 10.463 | deg | 0.15 | printed | table of the conditions, column (2) |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The picture on the display measures 38 x 23.1 mm. The patent evaluates points up to 566 mm and
  340 mm from the middle of the screen.
- Check: light from each of the listed points that fills the stop meets on the image within 0.014
  to 0.041 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
