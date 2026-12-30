# US5820240A, table 8: projector lens with a rear group that can be turned, straight position

- lens: US5820240A/table-8
- source: US5820240A
- example: TABLE 8, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere
- materials: index
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A lens group with the stop behind it and an afocal lens group throw a picture of a 20 mm x 20 mm
panel onto a screen 3.4 m away. The rear group can be turned when the screen is slanted. Here it
stands straight.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. 
- The patent prints no wavelength and no Abbe number. The index numbers are taken as those of the d
  line.

## System

- Object at a distance of 60.7 from surface 1.
- Stop: surface 7, diameter 14.
- Aperture: 14 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 5), (0, 10), (10, 10).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 36.045 | 9.5 | 1.7 |  |
| 2 | sphere | 118.267 | 8 | air |  |
| 3 | sphere | -46.391 | 2.78 | 1.578 |  |
| 4 | sphere | 40.574 | 3 | air |  |
| 5 | sphere | 124.23 | 6.63 | 1.708 |  |
| 6 | sphere | -46.972 | 9.54 | air |  |
| 7 | sphere | infinity | 19.4 | air | stop |
| 8 | sphere | 148.242 | 19.89 | 1.708 |  |
| 9 | sphere | -307.921 | 12 | air |  |
| 10 | sphere | -120.049 | 8.34 | 1.578 |  |
| 11 | sphere | 161.098 | 24 | air |  |
| 12 | sphere | -423.472 | 28.5 | 1.7 |  |
| 13 | sphere | -109.096 | 18.42 | air |  |
| 14 | sphere | 2487.853 | 10 | 1.7 |  |
| 15 | sphere | 254.693 | 25 | air |  |
| 16 | sphere | -225.611 | 5 | 1.7 |  |
| 17 | sphere | 1357.448 | 60 | air |  |
| 18 | sphere | -1616.694 | 60 | 1.7 |  |
| 19 | sphere | -171.56 | 3304.56 | air |  |
| 20 | sphere | infinity |  |  | image |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dist_y | distortion | object height y = 10 mm | 0.09 | % | 0.03 | printed | TABLE 10, 0 degrees |
| dist_d | distortion | object height (10, 10) mm | 0.18 | % | 0.05 | printed | TABLE 10, 0 degrees, from dy/r and dz/r |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent (Table 9) also turns the last three lenses by 10 degrees for a screen slanted by
  6.687 degrees.
- The patent prints the distortion with the sign of the direction (minus on one side, plus on the
  other). In the usual way of counting it is positive: the picture grows towards the edge.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
