# Projection lens for a tilted screen, embodiment 9

- lens: US6123425A/embodiment-9
- source: US6123425A
- example: Embodiment 9, table 13, position A, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, mirror, tilted and decentered
- materials: index
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A lens by Minolta that projects a picture at an angle onto a screen, for flat back-projection
television sets. Groups of round lenses are tilted against each other, so that the picture stays
rectangular although the screen is not parallel to the picture. Three groups have three different
axes: the second one is turned by 20 degrees, the third by 9 degrees, and the screen by 26.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each lens group as X, Y and an angle. X points along the light,
  positive angles turn the axis from X towards -Y. The shifts, tilts and distances here were
  calculated from these numbers.
- The wavelength of the index is not printed. The d line (587.56 nm) is assumed.

## System

- Object at a distance of 129.7 from surface 1.
- Stop: surface 8.
- Aperture: 12 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 20), (0, -20), (20, 0), (20, 20), (20, -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 25, plane.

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
| 8 | sphere | infinity | 39.982 | air | stop, surface 7 in the patent |
| 9 | sphere | -90.695 | 9.796 | 1.756 | surface 8 in the patent |
| 10 | sphere | -82.199 | 6.357 | air | surface 9 in the patent |
| 11 | sphere | -77.101 | 9.596 | 1.756 | surface 10 in the patent |
| 12 | sphere | -469.473 | 4.878 | air | surface 11 in the patent |
| 13 | sphere | -415.372 | 20.991 | 1.756 | surface 12 in the patent |
| 14 | sphere | -107.691 | 1.639 | air | surface 13 in the patent |
| 15 | sphere | 2557.741 | 18.752 | 1.756 | surface 14 in the patent |
| 16 | sphere | -349.002 | 26.9249202 | air | surface 15 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | -258.159 | 10 | 1.7 | surface 16 in the patent |
| 19 | sphere | 263.089 | 60 | air | surface 17 in the patent |
| 20 | sphere | 1101.819 | 35 | 1.7 | surface 18 in the patent |
| 21 | sphere | -1117.542 | 20 | air | surface 19 in the patent |
| 22 | sphere | 1570.2 | 70 | 1.7 | surface 20 in the patent |
| 23 | sphere | -381.633 | 1044.3515389 | air | surface 21 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 7 | 0 | 0 | -20 | 0 | 0 | decenter first |
| 17 | 0 | -37.0642933 | 11 | 0 | 0 | decenter first |
| 24 | 0 | -28.4971421 | -17.6 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| shift_y_side | error of the image place in y, divided by the ideal image height | object at (20, 0) | 0.0249 |  | 0.0008 | printed | table 16 |
| shift_x_side | error of the image place in x, divided by the ideal image height | object at (20, 0) | 0.0015 |  | 0.0008 | printed | table 16 |

## Printed but not compared

- Spot diagrams: only as figures.

## Notes

- Distortion: the patent prints the error of the image place, divided by the ideal image height,
  counted from the place where the middle ray lands. The ideal height is the object height times
  the magnification in x for small heights. The traced values are the same within 0.0005 for the
  point at the side.
- The stop goes with the group behind it and is tilted with it.
- Aperture: the printed radius of the stop is 10 mm. Here 6 mm is used for the check, since the
  outermost rays are less sharp.
- Position (A), screen at the reference place.
- Index 7: printed as 1.175600. The same lens has 1.75600 in table 12.
- The middle ray lands 9.8 mm beside the point that the table gives for the screen, but in its
  plane. The printed distortion factors are counted from there.
- Check: rays were traced through the 12 mm wide stop from six object points. They meet within
  0.01 to 1.37 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
