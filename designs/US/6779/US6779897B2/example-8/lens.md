# Four curved mirrors for a rear-projection television, example 8

- lens: US6779897B2/example-8
- source: US6779897B2
- example: Example 8
- type: projection
- elements: 0
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

The optics of a rear-projection television without any lens. A panel of 13.283 x 7.472 mm is
pictured on a screen of 111 x 62 cm. Four curved mirrors do all the work, and two flat ones fold
the way to the screen. The light meets the screen at a slant of 38 degrees in the middle. The
mirrors have shapes without an axis of symmetry, which keep the picture sharp and straight. By
Minolta, from the patent "Oblique projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place and the tilt of every surface in the axes of the screen. It counts
  tilts counterclockwise. The shifts, tilts and distances here were calculated from these numbers,
  seen from the panel.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes C(m,n) for the coefficient of x^m y^n.
- Field (x, y): a point of the panel, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 5, diameter 44.1.
- Aperture: 44.1 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 3.736), (0, -3.736), (6.6415, 0), (6.6415,
  3.736), (6.6415, -3.736).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.2053347 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 106377.218 | -180.8540409 | mirror | curved mirror, surface M1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 267.91 | 257.922029 | mirror | stop, curved mirror, surface M2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 570.148 | -241.14282 | mirror | curved mirror, surface M3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -993.286 | 279.4745147 | mirror | curved mirror, surface M4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -337.3900186 | mirror | flat mirror, surface M5 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 300 | mirror | flat mirror, surface M6 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | -94390 | -0.4304 | -310.9 | 26.45 |
| x^0 y^1 | 0.1684 | 0.04674 | 0.07535 | -1.238 |
| x^2 y^0 | -0.002258 | -1.645000E-04 | 5.066000E-04 | -0.001032 |
| x^0 y^2 | -0.002369 | -1.742000E-04 | 0.001925 | 0.001167 |
| x^2 y^1 | -9.083000E-06 | 6.569000E-08 | -1.293000E-05 | 1.086000E-05 |
| x^0 y^3 | 1.096000E-05 | 1.008000E-06 | -6.269000E-06 | 6.456000E-06 |
| x^4 y^0 | 8.012000E-09 | 7.508000E-10 | 2.246000E-07 | 1.133000E-09 |
| x^2 y^2 | -4.285000E-08 | -2.565000E-10 | 4.088000E-07 | -1.795000E-07 |
| x^0 y^4 | 2.231000E-08 | -2.336000E-09 | 5.380000E-08 | -4.084000E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.9866803 | -13.82 | 0 | 0 | decenter first |
| 4 | 0 | -18.6236542 | 1.706 | 0 | 0 | decenter first |
| 6 | 0 | -8.9906728 | -1.984 | 0 | 0 | decenter first |
| 8 | 0 | -325.7832276 | 44.422 | 0 | 0 | decenter first |
| 10 | 0 | 185.2881146 | -63.858 | 0 | 0 | decenter first |
| 12 | 0 | -167.3959463 | 8.596 | 0 | 0 | decenter first |
| 14 | 0 | -1.802 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| theta | angle between the light and the normal of the screen, middle of the picture | object point (0, 0), middle of the stop | 38.07 | deg | 0.05 | printed | TABLE 77 |
| DL | way of the light from the fourth mirror to the screen | object point (0, 0), middle of the stop | 1000.0 | mm | 2 | printed | TABLE 77 |
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 1 | printed | place of the screen in the table |
| y1 | half height of the picture on the screen | object points (0, 3.736) and (0, -3.736), middle of the stop | 311.0 | mm | 3.0 | printed | TABLE 59 |
| x1 | half width of the picture on the screen | object point (6.6415, 0), middle of the stop | 553.0 | mm | 22.1 | printed | TABLE 59 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The patent prints the F-numbers 3.1 in the width and 3.1 in the height, and no diameter of the
  stop. 44.1 mm was calculated: it gives the F-number 3.1 at the panel in the height. In the width
  the stop would have to be 51 mm wide, an ellipse.
- The table of this example has no stop. Mirror M2 was taken as the stop, because the stop of the
  examples 9 and 10 is close to it.
- Check: light from each of the listed points that fills the stop meets on the image within 0.226
  to 0.353 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
