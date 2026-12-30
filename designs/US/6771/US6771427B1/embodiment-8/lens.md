# Mirror system for a flat rear projection television, four tilted aspheric mirrors, F/3.5

- lens: US6771427B1/embodiment-8
- source: US6771427B1
- example: Embodiment 8, tables 21 to 23 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- f_number: 3.5
- numerical_aperture: 0.1426
- wavelength_um: 0.5876
- reading: AI

## Description

Four aspheric mirrors and one flat mirror enlarge a small display to a picture on the back of a
television screen, by NEC, from the patent "Imaging optical system". Every curved mirror is
shifted and a little tilted against the common reference axis. The light stays in a layer of 16 cm
in front of the screen. A display of 0.7 inches fills a screen of 40 inches. There is no glass
except the cover plate of the display, so there is hardly any color error.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives a shift in y and a rotation about x for each mirror, both counted from one
  straight reference axis on which the distances of the table are measured. The shifts, tilts and
  distances here were calculated from these numbers. A positive rotation in the patent (clockwise
  in the drawing) is a positive tilt about x here: with the other sign the spots are up to twice
  as large.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 0 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1426.
- Fields, object height in mm as (x, y): (0, -2.9), (0, -8.2), (0, -13.5), (7.1, -2.9), (7.1,
  -8.2), (7.1, -13.5).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- The middle of the light cone at the object is parallel to the axis.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | 1.48749 / 70.2 | cover glass, surface 1 in the patent |
| 2 | sphere | infinity | 47.45 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | even asphere | -58.87 | -44.01 | mirror | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | -58.04 | 55.9510336 | mirror | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | even asphere | -275.83 | -97.1596873 | mirror | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | even asphere | -67.6 | 97.161848 | mirror | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | -160 | mirror | flat mirror, surface 7 in the patent |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.4777 | -3.104800E-07 | -2.334500E-10 | 2.195700E-13 | -1.223700E-16 | -8.285400E-20 | 0 |
| 6 | -3.7602 | -6.874300E-06 | -3.986100E-09 | -6.321100E-11 | 4.070900E-13 | -1.060400E-15 | 0 |
| 8 | 0 | 3.571700E-07 | -7.777400E-11 | 1.018800E-14 | -7.335400E-19 | 2.184200E-23 | 0 |
| 10 | -5.9287 | 4.805100E-08 | -2.863000E-12 | 1.110600E-16 | -2.700800E-21 | 3.704700E-26 | -2.183700E-31 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0.69 | 0 | 0 | 0 | decenter first |
| 5 | 0 | 0.05 | -0.04 | 0 | 0 | decenter first |
| 7 | 0 | 1.4609392 | -0.16 | 0 | 0 | decenter first |
| 9 | 0 | 0.2591522 | 0.25 | 0 | 0 | decenter first |
| 11 | 0 | -2.0752111 | -0.05 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| screen_scale | distance of two image points divided by the distance of their object points, middle rays | object points (0, -4) and (0, -12) mm | 57.1 |  | 1.7 | printed | text: 0.7 inch display, 40 inch screen |

## Printed but not compared

- Distances of table 3 and conditions of table 4.

## Notes

- Path of the light: the table starts at the display and ends at the screen. The middle ray of
  each point leaves the display parallel to the reference axis. The patent does not say this here.
  For embodiments 1 and 2 it follows from the printed angles.
- Field: the patent does not print where the display stands beside the axis. The points used here
  cover a display of 0.7 inches (14.2 x 10.6 mm) from 2.9 to 13.5 mm below the axis. This was
  found by tracing. The other side of the axis is almost as sharp.
- Aperture: the patent prints a cone of 16.4 degrees (F-number about 3.5) for the light that the
  lens takes from the display. The number is the sine of half of it.
- Check: rays were traced from the display to the screen. The spots on the screen are 0.4 to 0.7
  mm (rms diameter), which is 7 to 13 thousandths of a mm on the display.
- Surface 1 has a star like the aspheres in table 21, but the patent prints no terms for it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
