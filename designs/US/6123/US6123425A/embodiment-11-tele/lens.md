# Zoom projection lens for a tilted screen, embodiment 11, 8.28 times

- lens: US6123425A/embodiment-11-tele
- source: US6123425A
- example: Embodiment 11, table 18, position T, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, mirror, tilted and decentered
- materials: index
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A lens by Minolta that projects a picture at an angle onto a screen, for flat back-projection
television sets. Groups of round lenses are tilted against each other, so that the picture stays
rectangular although the screen is not parallel to the picture. This one is a zoom lens: lenses of
the second group move along its tilted axis and change the size of the picture by a factor of 1.9,
while the picture stays rectangular.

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

- Object at a distance of 44 from surface 1.
- Stop: surface 16.
- Aperture: 8 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 3), (0, -3), (3, 0), (3, 3), (3, -3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 39, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 11.1707064 | air | plane parallel to the object, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 29.122 | 7.125 | 1.7 | surface 1 in the patent |
| 4 | sphere | 259.634 | 6 | air | surface 2 in the patent |
| 5 | sphere | -34.045 | 2.085 | 1.578 | surface 3 in the patent |
| 6 | sphere | 30.563 | 3 | air | surface 4 in the patent |
| 7 | sphere | 87.859 | 4.973 | 1.708 | surface 5 in the patent |
| 8 | sphere | -35.272 | 2.1135823 | air | surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | 43.616 | 1.4 | 1.67003 | surface 7 in the patent |
| 11 | sphere | 16 | 6.1 | air | surface 8 in the patent |
| 12 | sphere | -89.833 | 1.2 | 1.744 | surface 9 in the patent |
| 13 | sphere | 90.321 | 1.1 | air | surface 10 in the patent |
| 14 | sphere | 29.006 | 3.2 | 1.70055 | surface 11 in the patent |
| 15 | sphere | 125.79 | 24.104 | air | surface 12 in the patent |
| 16 | sphere | infinity | 1 | air | stop, surface 13 in the patent |
| 17 | sphere | 32.893 | 2.4 | 1.691 | surface 14 in the patent |
| 18 | sphere | -68.245 | 0.15 | air | surface 15 in the patent |
| 19 | sphere | 16.011 | 3.5 | 1.6228 | surface 16 in the patent |
| 20 | sphere | 34.207 | 2.3 | air | surface 17 in the patent |
| 21 | sphere | -108.225 | 4 | 1.80518 | surface 18 in the patent |
| 22 | sphere | 15.185 | 2.1 | air | surface 19 in the patent |
| 23 | sphere | 161.817 | 2 | 1.6398 | surface 20 in the patent |
| 24 | sphere | -25.266 | 9.896 | air | surface 21 in the patent |
| 25 | sphere | -50.1 | 1.6 | 1.70055 | surface 22 in the patent |
| 26 | sphere | -15.475 | 0.55 | air | surface 23 in the patent |
| 27 | sphere | -28.09 | 0.6 | 1.744 | surface 24 in the patent |
| 28 | sphere | 48.182 | 3.05 | air | surface 25 in the patent |
| 29 | sphere | -10.229 | 0.7 | 1.67003 | surface 26 in the patent |
| 30 | sphere | -22.325 | 5.9408902 | air | surface 27 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | sphere | 58.991 | 6.63 | 1.708 | surface 28 in the patent |
| 33 | sphere | -60.294 | 4 | air | surface 29 in the patent |
| 34 | sphere | -18.319 | 2.78 | 1.578 | surface 30 in the patent |
| 35 | sphere | -79.557 | 8 | air | surface 31 in the patent |
| 36 | sphere | -38.309 | 9.5 | 1.7 | surface 32 in the patent |
| 37 | sphere | -41.221 | 366.1905036 | air | surface 33 in the patent |
| 38 | coordinate break |  | 0 |  |  |
| 39 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.7099838 | 0.03 | 0 | 0 | decenter first |
| 9 | 0 | 4.0121376 | 0.569 | 0 | 0 | decenter first |
| 31 | 0 | -0.0676065 | -0.691 | 0 | 0 | decenter first |
| 38 | 0 | 47.6542297 | 0.474 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification in x | small object height | -8.28 |  | 0.03 | printed | table 18 |
| shift_y_side | error of the image place in y, divided by the ideal image height | object at (3, 0) | -0.0004 |  | 0.0008 | printed | table 20 |
| shift_x_side | error of the image place in x, divided by the ideal image height | object at (3, 0) | -0.0001 |  | 0.0008 | printed | table 20 |

## Printed but not compared

- Spot diagrams: only as figures.

## Notes

- Distortion: the patent prints the error of the image place, divided by the ideal image height,
  counted from the place where the middle ray lands. The ideal height is the object height times
  the magnification in x for small heights. The traced values are the same within 0.0005 for the
  point at the side.
- Magnification: printed as the magnification in x for small heights.
- The middle group starts at the printed place plus the printed distance D2, along its axis. With
  it the sums of the changing distances stay the same.
- Positions: this is the narrow end. The middle position has the magnification -11.40; it was
  traced too and fits.
- The middle ray lands 24.7 mm beside the printed middle of the screen: the picture gets smaller
  towards one side.
- Check: rays were traced through the 6 mm wide stop from six object points. They meet within 0.06
  to 0.10 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
- Aperture: the printed radius of the stop is 4 mm. The check with rays was made with a narrower
  stop.
