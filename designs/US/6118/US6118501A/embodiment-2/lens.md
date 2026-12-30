# Projector lens with shifted and turned lenses, for a tilted-light mirror display

- lens: US6118501A/embodiment-2
- source: US6118501A
- example: embodiment 2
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
- Stop: surface 10, diameter 32.036.
- Aperture: 32.036 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 340), (0, -340), (566, 0), (566, 340), (566,
  -340).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.1 | air | plane parallel to the screen |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 103.355 | 1.5 | 1.6958 / 53.789 | surface 2 in the patent |
| 4 | sphere | 44.929 | 16.377 | air | surface 3 in the patent |
| 5 | sphere | 162.886 | 15 | 1.4875 / 70.44 | surface 4 in the patent |
| 6 | even asphere | 46.791 | 145.789049 | air | surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | 69.314 | 4.067 | 1.7985 / 22.6 | surface 6 in the patent |
| 9 | sphere | 265.314 | 21.594 | air | surface 7 in the patent |
| 10 | sphere | infinity | 10.561 | air | stop, surface 8 in the patent |
| 11 | sphere | -83.217 | 15 | 1.8267 / 24.179 | surface 9 in the patent |
| 12 | sphere | 68.657 | 0.1 | air | surface 10 in the patent |
| 13 | even asphere | 59.816 | 15 | 1.6543 / 55.745 | surface 11 in the patent |
| 14 | sphere | -63.017 | 2.0012404 | air | surface 12 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | 127.713 | 6.809 | 1.5168 / 65.261 | surface 13 in the patent |
| 17 | sphere | 746.072 | 110 | air | surface 14 in the patent |
| 18 | sphere | 58.547 | 15 | 1.7545 / 51.57 | surface 15 in the patent |
| 19 | sphere | 101.156 | 3 | air | surface 16 in the patent |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.8 | -9.562070E-07 | -2.367750E-10 | -9.684580E-14 | -4.189440E-17 | 0 |
| 13 | 0 | -1.021610E-06 | -2.858140E-09 | 1.310480E-11 | -2.569180E-14 | 1.908530E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 13.027 | -2.593 | 0 | 0 | decenter first |
| 7 | 0 | -20.8193369 | 3.87 | 0 | 0 | decenter first |
| 15 | 0 | 19.2824414 | 6.707 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| theta_i | angle between the light and the normal of the screen, for the ray through the middle of the stop | middle of the screen | 0.662 | deg | 0.1 | printed | table of the conditions, column (1) |
| theta_o | angle between the same ray and the normal of the display | middle of the screen | 10.274 | deg | 0.15 | printed | table of the conditions, column (2) |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The picture on the display measures 38 x 23.1 mm. The patent evaluates points up to 566 mm and
  340 mm from the middle of the screen.
- The table has 110 mm of air between the surfaces 14 and 15 of the patent. The glass prism of
  embodiment 1 is not in it.
- Check: light from each of the listed points that fills the stop meets on the image within 0.011
  to 0.050 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
