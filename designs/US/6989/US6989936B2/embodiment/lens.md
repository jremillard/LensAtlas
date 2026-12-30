# Projector zoom with three free-form mirrors, 50 to 100 times

- lens: US6989936B2/embodiment
- source: US6989936B2
- example: the embodiment, tables 1 to 5
- type: projection
- elements: 12
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A projector zoom by Canon that throws the picture of a 0.7 inch chip steeply upwards onto a screen
only 1.7 m away. Four moving groups of ordinary lenses change the size of the picture by a factor of
two, from 70 to 35 inch. Behind them stand three fixed mirrors with free shapes. They magnify the
picture once more and make it a sharp rectangle, although the light meets the screen at an angle. A
first picture forms in the air between the mirrors, so the whole system stays small. Mirrors have no
color error.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: z is the sum of the coefficients times x^m y^n. The patent calls them C(mn), with m
  for x and n for y.
- Field (x, y): a point of the chip, in mm. The middle ray of each beam starts parallel to the z axis.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5 from surface 1.
- Stop: surface 16.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 0), (0, 5.334), (0, -5.334), (7.112, 0), (7.112, 5.334),
  (7.112, -5.334).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 24, plane.

| position | NA at the object | d4 | d7 | d10 | d12 | d15 |
|---|---|---|---|---|---|---|
| 1 | 0.25 | 3.24 | 16.28 | 0.1 | 32.73 | 5 |
| 2 | 0.1875 | 27.24 | 0.1 | 3.59 | 18.69 | 7.73 |
| 3 | 0.125 | 46.69 | 1.25 | 4.21 | 0.2 | 5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28 | 1.743972 / 44.85 | color prism, front |
| 2 | sphere | infinity | 1.5 | air | color prism, back |
| 3 | sphere | 51.26475 | 3.49 | 1.633748 / 38.11 |  |
| 4 | sphere | -452.37186 | d4 | air |  |
| 5 | sphere | -31.7164 | 10 | 1.743972 / 44.85 |  |
| 6 | sphere | -25.2006 | 10 | 1.745569 / 31.8 |  |
| 7 | sphere | -55.22595 | d7 | air |  |
| 8 | sphere | -111.70363 | 1.2 | 1.753398 / 29.37 |  |
| 9 | sphere | 77.97774 | 8.45 | 1.487490 / 70.41 |  |
| 10 | sphere | -64.88973 | d10 | air |  |
| 11 | asphere | 54.55639 | 12.48 | 1.509931 / 68.07 | asphere |
| 12 | asphere | -45.6045 | d12 | air | asphere |
| 13 | sphere | -857.55314 | 2.31 | 1.755201 / 27.58 |  |
| 14 | sphere | -70.38116 | 1.2 | 1.726897 / 44.74 |  |
| 15 | sphere | 184.22618 | d15 | air |  |
| 16 | sphere | infinity | 30 | air | stop |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | -58.6405084 | mirror | mirror 1 |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 110.7117638 | mirror | mirror 2 |
| 21 | coordinate break |  | 0 |  |  |
| 22 | XY polynomial | infinity | -1802.6973396 | mirror | mirror 3 |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.1014 | -7.41151E-07 | 2.00459E-10 | 1.21102E-12 | -2.9134E-15 |
| 12 | -1.404277 | 5.11012E-07 | 3.81259E-11 | 8.07843E-13 | -2.446E-15 |

| term | surface 18 | surface 20 | surface 22 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -5.4816E-04 | -2.4498E-04 | -4.3789E-03 |
| x^0 y^2 | -7.6817E-04 | -1.4288E-03 | -3.7384E-03 |
| x^2 y^1 | -5.0926E-06 | -3.2496E-05 | -4.0971E-06 |
| x^0 y^3 | -4.6677E-06 | -4.4092E-05 | -2.0569E-06 |
| x^4 y^0 | -1.1909E-07 | -1.4020E-07 | 3.3228E-08 |
| x^2 y^2 | -1.8460E-07 | -7.6650E-07 | 1.3535E-08 |
| x^0 y^4 | -7.2932E-08 | -5.8199E-07 | -5.1503E-10 |
| x^4 y^1 | -3.5784E-09 | -1.8039E-08 | -5.3496E-11 |
| x^2 y^3 | -4.6821E-09 | -4.1937E-08 | 1.2236E-10 |
| x^0 y^5 | -8.8808E-10 | -2.2496E-08 | 1.5486E-11 |
| x^6 y^0 | -1.6808E-10 | -4.4718E-10 | -5.4472E-12 |
| x^4 y^2 | -2.0315E-10 | -8.9109E-10 | -7.1899E-13 |
| x^2 y^4 | 8.4099E-11 | -1.0567E-09 | 9.7033E-13 |
| x^0 y^6 | -7.1686E-12 | -7.9679E-10 | 4.3651E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 17 | 0 | 0 | 25.9985793 | 0 | 0 | decenter first |
| 19 | 0 | 28.599087 | 4.0728591 | 0 | 0 | decenter first |
| 21 | 0 | 44.5635843 | -14.1835839 | 0 | 0 | decenter first |
| 23 | 0 | 245.0843486 | -15.8878545 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx1 | width of the picture divided by the width of the chip | position 1, object points (0, 0) and (7.112, 0) | 100 |  | 0.8 | printed | text: 14.224 mm wide chip, 1422.4 mm wide picture |
| my1 | height of the picture divided by the height of the chip | position 1, object points (0, 5.334) and (0, -5.334) | 100 |  | 0.8 | printed | text: 10.668 mm high chip, 1066.8 mm high picture |
| mx3 | width of the picture divided by the width of the chip | position 3, object points (0, 0) and (7.112, 0) | 50 |  | 0.4 | printed | text: 711.2 mm wide picture |
| my3 | height of the picture divided by the height of the chip | position 3, object points (0, 5.334) and (0, -5.334) | 50 |  | 0.4 | printed | text: 533.4 mm high picture |
| mc1 | magnification of surfaces 1 to 15 | position 1, light from the chip | -4.08 |  | 0.02 | printed | text: magnification of optical block C |
| mc2 | magnification of surfaces 1 to 15 | position 2, light from the chip | -3.07 |  | 0.02 | printed | text: magnification of optical block C |
| mc3 | magnification of surfaces 1 to 15 | position 3, light from the chip | -2.05 |  | 0.02 | printed | text: magnification of optical block C |

## Printed but not compared

- Lateral aberrations and distortion grids: only as curves in figures.
- Focal lengths of the lens part, 46.87 and 92.85 mm at the ends: the table gives 46.91 and 92.58.

## Notes

- The aperture 0.25 is the one of position 1; the table of the positions has the others.
- The distance from the chip to the prism is not printed. With 5.0 mm the picture is sharp on the
  screen and the three printed magnifications of the lens part fit exactly.
- The space behind surface 12 is printed twice for position 1: 32.73 in table 2 and 26.74 in table
  5. Only 32.73 fits. For the positions 2 and 3 table 5 prints 14.24 and 1.86; with them the picture
  is blurred by 25 and 9 mm. The stop and the mirrors stay in place, so the five spaces must have
  the same sum, 57.35, at every position. That gives 18.69 and 0.20, and with these numbers the
  picture is sharp and all printed magnifications fit. They are used here.
- The space behind surface 15 is 35.00 in table 2 (to the first mirror) and 5.00 in table 5. The
  first is the distance to the mirror, the second the one to the stop, which stands 30 mm in front
  of the mirror.
- The patent gives the place of each mirror. Its angles are counted from the direction of the light
  that comes in. The shifts, tilts and distances here were calculated from the places; the printed
  angles 26.00, 21.93 and 7.74 follow from them within 0.05 degrees.
- Traced with light parallel to the axis in the middle of each beam: the points meet on the screen
  within 1.0 to 3.7 mm (rms diameter) in position 1, 0.7 to 2.8 mm in position 2 and 0.6 to 1.6 mm
  in position 3. The picture is 100.0, 74.9 and 50.0 times as wide as the chip.
- The numbers were read by an AI from the text of the patent and traced before they were taken.
