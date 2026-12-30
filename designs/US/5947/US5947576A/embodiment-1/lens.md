# US5947576A, embodiment 1: overhead projector lens for a slanted beam, screen at 2 m

- lens: US5947576A/embodiment-1
- source: US5947576A
- example: Embodiment 1, TABLE 1 and TABLE 2, in text.md
- type: projection
- elements: 6
- surfaces: sphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projection lens for an overhead projector that throws the picture upwards at 32 degrees onto a
wall without a slanted (keystone) picture. The screen is almost parallel to the original. The
front and the rear lens group are each turned and shifted, and so is the stop. The light is traced
from the screen to the original.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each group, of the stop, the screen and the original as X, Y and
  an angle, from the middle of the stop. Its X is z here. The shifts, tilts and distances here
  were calculated from these numbers. Surface 1 is a plane in air, added to have axes parallel to
  the screen.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1928.18 from surface 1.
- Stop: surface 9, diameter 35, turned by 30 degrees.
- Aperture: 35 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 1200), (0, 1950), (0, 450), (750, 1200), (750, 1950),
  (750, 450).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | plane parallel to the screen, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 98.984 | 22 | 1.6968 / 56.47 | surface 1 in the patent |
| 4 | sphere | 465.224 | 8 | 1.58144 / 40.83 | surface 2 in the patent |
| 5 | sphere | 95.452 | 12 | air | surface 3 in the patent |
| 6 | sphere | 493.822 | 10 | 1.618 / 63.39 | surface 4 in the patent |
| 7 | sphere | infinity | 8.5008868 | air | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 3.4881259 | air | stop |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -106.144 | 12.5 | 1.618 / 63.39 | surface 6 in the patent |
| 12 | sphere | -71.927 | 8.5 | air | surface 7 in the patent |
| 13 | sphere | -56.675 | 8 | 1.58144 / 40.83 | surface 8 in the patent |
| 14 | sphere | -136.513 | 20 | 1.6968 / 56.47 | surface 9 in the patent |
| 15 | sphere | -84.93 | 316.7045955 | air | surface 10 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 13.8 | 6.5 | 0 | 0 | decenter first |
| 8 | 0 | -6.996077 | 23.5 | 0 | 0 | decenter first |
| 10 | 0 | 13.3183887 | -25.6 | 0 | 0 | decenter first |
| 16 | 0 | -185.179268 | -0.1 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y0 | image height in y | object height y = 1200 mm, the middle of the screen, measured from the middle of the original | 0 | mm | 0.3 | printed | TABLE 2, center of the original |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The table is written from the screen to the original, and so is this file: the object is the
  screen, the image is the original.
- The patent does not say in words which way the angles count. With all of them turning the axes
  from the screen towards the middle of the original, the middle of the screen lands within 0.05
  mm of the printed middle of the original and the blur is 0.3 to 0.6 mm there for a picture of
  about 270 mm x 260 mm. With the other sign it is several times larger.
- The patent also prints the places of screen and original for 1.5 m (screen at X -1500.0, Y
  905.6, original at X 382.2, Y -215.4) and 2.4 m (screen at X -2400.0, Y 1449.1, original at X
  349.6, Y -196.9). They were traced too: the middle of the screen lands on the middle of the
  original within 0.01 mm.
- Embodiment 3 of the patent prints the same numbers as embodiment 1.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
