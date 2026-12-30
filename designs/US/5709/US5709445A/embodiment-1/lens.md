# Projector lens that throws a square picture upwards onto a screen tilted by 36 degrees, 13.7 times

- lens: US5709445A/embodiment-1
- source: US5709445A
- example: first embodiment, TABLES 1 and 2
- type: projection
- elements: 5
- surfaces: sphere, tilted and decentered
- materials: index only
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projection lens that stands below the screen. The object and the screen are not parallel: the
screen is tilted by about 36 degrees against the object. The lens has three groups. They are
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
- Stop: surface 8, diameter 8.
- Aperture: 8 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 20), (0, -20), (20, 0), (20, 20), (20, -20).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 9.9999629 | air | plane parallel to the object |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 101.423 | 10 | 1.6968 | surface 1 in the patent |
| 4 | sphere | -1081.42 | 6.5818 | air | surface 2 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | 50.4431 | 10 | 1.6968 | surface 3 in the patent |
| 7 | sphere | 74.6787 | 37 | air | surface 4 in the patent |
| 8 | sphere | infinity | 1 | air | stop |
| 9 | sphere | -1008.24 | 10 | 1.80518 | surface 5 in the patent |
| 10 | sphere | 71.1607 | 70 | air | surface 6 in the patent |
| 11 | sphere | -85.4752 | 15 | 1.59844 | surface 7 in the patent |
| 12 | sphere | -57.3316 | -6.1053876 | air | surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | -7780.53 | 30 | 1.59844 | surface 9 in the patent |
| 15 | sphere | -480.866 | 1967.2755219 | air | surface 10 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are the index alone. The patent prints no Abbe numbers.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.2997862 | 0.7612 | 0 | 0 | decenter first |
| 5 | 0 | -6.0457 | -5.9433 | 0 | 0 | decenter first |
| 13 | 0 | 97.8179386 | -17.8404 | 0 | 0 | decenter first |
| 16 | 0 | -569.0334117 | -13.134 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | height of the picture divided by the height of the object, along y | object points 20 mm above and below the middle, middle of the stop | -13.7 |  | 0.05 | printed | text: "Projection magnification in the center light ray vicinity" |
| theta_i | angle between the screen and the object | from the table | 36 | deg | 0.6 | printed | text: "about 36 degrees" |

## Printed but not compared

- Distortion for five points, TABLE 3: the patent does not say exactly how it measures the ideal
  picture on the tilted screen. Traced here in y: -0.0263, -0.0237 and 0.0230 for the first,
  second and fourth point. Printed: -0.0234, -0.0265 and 0.0242, so the first two seem to be
  exchanged.
- Spot diagrams and drawings of the picture in figures of the patent.

## Notes

- Focal lengths of the second and the third group, printed: 1100.2 and 855.15 mm. From the table:
  1100.2 and 855.15 mm.
- Check: light from each of the listed points that fills the stop meets on the image within 0.407
  to 1.458 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
