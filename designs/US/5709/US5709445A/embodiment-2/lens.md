# Projector lens that throws a square picture upwards onto a screen tilted by 29 degrees, 4 times

- lens: US5709445A/embodiment-2
- source: US5709445A
- example: second embodiment, TABLES 4 and 5
- type: projection
- elements: 14
- surfaces: sphere, tilted and decentered
- materials: index only
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projection lens that stands below the screen. The object and the screen are not parallel: the
screen is tilted by about 29 degrees against the object. The lens has three groups. They are
shifted and turned against each other, and the middle one hardly bends the light as a whole (it is
nearly afocal). So the picture is square and sharp all over. By Minolta, from the patent "Oblique
projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (X, Y) and the tilt ANG of each group, of the object and of the image
  in the axes of the first lens, with X along the light and Y upwards. It counts a tilt clockwise
  as positive. The shifts, tilts and distances here were calculated from these numbers.
- Field (x, y): a point of the object, in mm, in the axes of surface 1.
- The index is taken as at the d line (587.56 nm).

## System

- Object at a distance of 90 from surface 1.
- Stop: surface 14, diameter 10.
- Aperture: 10 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 10), (0, -10), (10, 0), (10, 10), (10, -10).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -27.999993 | air | plane parallel to the object |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 89.3886 | 2.8 | 1.6968 | surface 1 in the patent |
| 4 | sphere | -35.5226 | 0.1 | air | surface 2 in the patent |
| 5 | sphere | 39.989 | 4 | 1.618 | surface 3 in the patent |
| 6 | sphere | 85.3628 | 3 | air | surface 4 in the patent |
| 7 | sphere | -25.9952 | 3 | 1.80518 | surface 5 in the patent |
| 8 | sphere | 65.2793 | 1.4 | air | surface 6 in the patent |
| 9 | sphere | 245.938 | 6 | 1.618 | surface 7 in the patent |
| 10 | sphere | -35.5682 | 0.3116 | air | surface 8 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | 54.4698 | 3.8 | 1.618 | surface 9 in the patent |
| 13 | sphere | -108.158 | 0.8 | air | surface 10 in the patent |
| 14 | sphere | infinity | 0.8 | air | stop |
| 15 | sphere | 220.155 | 2.8 | 1.80518 | surface 11 in the patent |
| 16 | sphere | -32.7733 | 1.4 | 1.691 | surface 12 in the patent |
| 17 | sphere | 28.7551 | 2.8 | air | surface 13 in the patent |
| 18 | sphere | 332.613 | 2.6 | 1.80518 | surface 14 in the patent |
| 19 | sphere | 337.193 | 2.2 | 1.5168 | surface 15 in the patent |
| 20 | sphere | 46.5448 | 4.4 | air | surface 16 in the patent |
| 21 | sphere | -27.5995 | 2.2 | 1.618 | surface 17 in the patent |
| 22 | sphere | -263.016 | 26.889 | air | surface 18 in the patent |
| 23 | sphere | -56.8156 | 5.4 | 1.618 | surface 19 in the patent |
| 24 | sphere | -36.3745 | 0.1 | air | surface 20 in the patent |
| 25 | sphere | 201.077 | 11.2 | 1.4931 | surface 21 in the patent |
| 26 | sphere | -45.8878 | 0.4 | air | surface 22 in the patent |
| 27 | sphere | -47.1069 | 1.8 | 1.74 | surface 23 in the patent |
| 28 | sphere | -88.6808 | 5.3009193 | air | surface 24 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | 383.469 | 8 | 1.5168 | surface 25 in the patent |
| 31 | sphere | -323.842 | 405.8864948 | air | surface 26 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity |  |  | image |

Materials are the index alone. The patent prints no Abbe numbers.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.1535311 | -3.6172 | 0 | 0 | decenter first |
| 11 | 0 | -0.4664 | -3.1711 | 0 | 0 | decenter first |
| 29 | 0 | 28.4672373 | -8.1378 | 0 | 0 | decenter first |
| 32 | 0 | -49.1142992 | -14.1839 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | height of the picture divided by the height of the object, along y | object points 10 mm above and below the middle, middle of the stop | -4.0 |  | 0.05 | printed | text: "Projection magnification in the center light ray vicinity" |
| theta_i | angle between the screen and the object | from the table | 29 | deg | 0.6 | printed | text: "about 29 degrees" |

## Printed but not compared

- Distortion for five points, TABLE 6: the patent does not say exactly how it measures the ideal
  picture on the tilted screen. Traced here in y for the fourth point: 0.0154. Printed: 0.0157.
- Spot diagrams and drawings of the picture in figures of the patent.

## Notes

- Focal lengths of the second and the third group, printed: -593.8 and 341 mm. From the table:
  -579.0 and 341.04 mm.
- Check: light from each of the listed points that fills the stop meets on the image within 0.270
  to 0.590 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
