# Projection lens for a tilted screen, three groups tilted against each other, 10.7 times

- lens: US6123425A/embodiment-2
- source: US6123425A
- example: Embodiment 2, table 2, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A lens by Minolta that projects a picture at an angle onto a screen, for flat back-projection
television sets. Groups of round lenses are tilted against each other, so that the picture stays
rectangular although the screen is not parallel to the picture. The table starts at the screen, so
here the light runs from the large picture to the small one.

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
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 441 from surface 1.
- Stop: surface 10.
- Aperture: 4 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 100), (0, -100), (100, 0), (100, 100), (100, -100).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 110.6127795 | air | plane parallel to the object, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 27.8 | 11 | 1.7725 / 49.77 | surface 1 in the patent |
| 4 | sphere | 59.815 | 5 | air | surface 2 in the patent |
| 5 | sphere | -47.495 | 2 | 1.5927 / 35.45 | surface 3 in the patent |
| 6 | sphere | 189.405 | 3 | air | surface 4 in the patent |
| 7 | sphere | -910.034 | 4 | 1.7725 / 49.77 | surface 5 in the patent |
| 8 | sphere | -41.281 | 1.8979948 | air | surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 2 | air | stop |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | 479.676 | 3 | 1.5168 / 64.2 | surface 7 in the patent |
| 13 | sphere | -268.229 | 7.3210517 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -12.138 | 2 | 1.8335 / 21 | surface 9 in the patent |
| 16 | sphere | -27.148 | 10 | air | surface 10 in the patent |
| 17 | sphere | -34.306 | 9 | 1.6968 / 56.47 | surface 11 in the patent |
| 18 | sphere | -27.145 | 0.1 | air | surface 12 in the patent |
| 19 | sphere | -112.515 | 11 | 1.6968 / 56.47 | surface 13 in the patent |
| 20 | sphere | -52.438 | 0.1 | air | surface 14 in the patent |
| 21 | sphere | 590.797 | 12 | 1.6968 / 56.47 | surface 15 in the patent |
| 22 | sphere | -107.35 | 0.1 | air | surface 16 in the patent |
| 23 | sphere | 110.893 | 12 | 1.6968 / 56.47 | surface 17 in the patent |
| 24 | sphere | -664.187 | 0.1 | air | surface 18 in the patent |
| 25 | sphere | 59.588 | 11 | 1.6968 / 56.47 | surface 19 in the patent |
| 26 | sphere | 110.552 | 13.5080656 | air | surface 20 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 179.2298567 | -13.018 | 0 | 0 | decenter first |
| 9 | 0 | 2.3447549 | -4.982 | 0 | 0 | decenter first |
| 11 | 0 | 0 | 5.531 | 0 | 0 | decenter first |
| 14 | 0 | -2.8323998 | 5.418 | 0 | 0 | decenter first |
| 27 | 0 | 8.2382499 | -6.953 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray from the middle of the object, through the middle of the stop, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.05 | printed | table 2, place of the image |

## Printed but not compared

- Spot diagrams: only as figures.

## Notes

- The table starts at the screen (580 mm in front of the lens) and ends at the small picture. In
  use the light runs the other way.
- The sums of the lens powers in front of and behind the stop are printed as 0.01934 and
  0.0038496. The table gives 0.019343 and 0.003856. That proves radii, thicknesses and indices.
- The middle ray lands 0.03 mm beside the middle of the small picture and the light is sharp
  there.
- Aperture: not printed. 4 mm is a choice. Field: 100 mm on the screen is a choice too.
- Embodiments 1 and 3 are not in LensAtlas: their pictures are not sharp at the printed place, so
  a number in each table is wrong.
- Glass 1.8335 is printed with the Abbe number 21.0, which no common glass has. It has no
  influence at one color.
- Check: rays were traced through the 4 mm wide stop from six object points. They meet within 0.01
  to 0.04 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
