# US5820240A, table 5: projector lens whose rear group can be turned, straight position

- lens: US5820240A/table-5
- source: US5820240A
- example: TABLE 5, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: index
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

Two f-theta lens groups with the stop between them throw a picture of a 40 mm x 40 mm panel onto a
screen. The rear group can be turned around the middle of the stop when the screen is slanted.
Here it stands straight.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. 
- The patent prints no wavelength and no Abbe number. The index numbers are taken as those of the d
  line.

## System

- Object at a distance of 129.7 from surface 1.
- Stop: surface 7, diameter 20.
- Aperture: 20 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 10), (0, 20), (20, 20).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 80.622 | 12.702 | 1.765 |  |
| 2 | sphere | -207.716 | 0.544 | air |  |
| 3 | sphere | 57.486 | 9.073 | 1.765 |  |
| 4 | sphere | 137.219 | 4.536 | air |  |
| 5 | sphere | -227.078 | 7.349 | 1.511 |  |
| 6 | sphere | 33.679 | 43.55 | air |  |
| 7 | sphere | infinity | 39.982 | air | stop |
| 8 | sphere | -90.695 | 9.796 | 1.756 |  |
| 9 | sphere | -82.199 | 6.357 | air |  |
| 10 | sphere | -77.101 | 9.596 | 1.756 |  |
| 11 | sphere | -469.473 | 4.878 | air |  |
| 12 | sphere | -415.372 | 20.991 | 1.756 |  |
| 13 | sphere | -107.691 | 1.639 | air |  |
| 14 | sphere | 2557.741 | 18.751 | 1.756 |  |
| 15 | sphere | -349.002 | 493.839 | air |  |
| 16 | sphere | infinity |  |  | image |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dist_y | distortion | object height y = 20 mm | 0.5 | % | 0.03 | printed | TABLE 7, 0 degrees |
| dist_d | distortion | object height (20, 20) mm | 1.09 | % | 0.05 | printed | TABLE 7, 0 degrees, from dy/r and dz/r |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent (Table 6) also turns the rear group with its screen by 10 degrees (middle of the
  screen at X 686.632, Y 35.726, angle -10) and 20 degrees (X 696.861, Y 70.367, angle -20). Both
  were traced and are as sharp as the straight position. The system of Table 1 is nearly the same
  as the one at 20 degrees.
- The patent prints the distortion with the sign of the direction (minus on one side, plus on the
  other). In the usual way of counting it is positive: the picture grows towards the edge.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
