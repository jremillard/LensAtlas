# US5820240A, table 1: projector lens for a slanted screen

- lens: US5820240A/table-1
- source: US5820240A
- example: TABLE 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, tilted and decentered
- materials: index
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A lens group with its focus at the stop and a second group that is turned by 20 degrees around the
middle of the stop throw a picture of a 40 mm x 40 mm panel onto a screen that is slanted by 20
degrees. Both groups are f-theta lenses, so the picture has hardly any keystone distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. 
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each lens group as X, Y and an angle; its X is z here. Its angles
  count clockwise, as the tilts about x do here. The shifts, tilts and distances here were
  calculated from these numbers.
- The patent prints no wavelength and no Abbe number. The index numbers are taken as those of the d
  line.

## System

- Object at a distance of 129.7 from surface 1.
- Stop: surface 8, diameter 20.
- Aperture: 20 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 20), (0, -20), (20, 0), (20, 20), (20, -20).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 80.622 | 12.702 | 1.765 | surface 1 in the patent |
| 2 | sphere | -207.716 | 0.544 | air | surface 2 in the patent |
| 3 | sphere | 57.486 | 9.073 | 1.765 | surface 3 in the patent |
| 4 | sphere | 137.219 | 4.536 | air | surface 4 in the patent |
| 5 | sphere | -227.078 | 7.349 | 1.511 | surface 5 in the patent |
| 6 | sphere | 33.679 | 43.55 | air | surface 6 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | 39.982 | air | stop |
| 9 | sphere | -90.695 | 9.796 | 1.756 | surface 7 in the patent |
| 10 | sphere | -82.199 | 6.357 | air | surface 8 in the patent |
| 11 | sphere | -77.101 | 9.596 | 1.756 | surface 9 in the patent |
| 12 | sphere | -469.473 | 4.878 | air | surface 10 in the patent |
| 13 | sphere | -415.372 | 20.991 | 1.756 | surface 11 in the patent |
| 14 | sphere | -107.691 | 1.639 | air | surface 12 in the patent |
| 15 | sphere | 2557.741 | 18.751 | 1.756 | surface 13 in the patent |
| 16 | sphere | -349.002 | 493.0364156 | air | surface 14 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are the index alone.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 7 | 0 | 0 | -20 | 0 | 0 | decenter first |
| 17 | 0 | -139.6296177 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y0 | image height in y | middle of the panel, measured from the printed middle of the screen | 0 | mm | 0.2 | printed | TABLE 1, image plane |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The same two lens groups in a straight line are the system of Table 5.
- The screen is sharp from corner to corner in the trace: the blur (two times the rms radius) is
  0.01 to 0.14 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
