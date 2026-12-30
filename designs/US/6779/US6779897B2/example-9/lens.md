# Four curved mirrors for a rear-projection television, example 9

- lens: US6779897B2/example-9
- source: US6779897B2
- example: Example 9
- type: projection
- elements: 0
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

The optics of a rear-projection television without any lens. A panel of 26.624 x 19.968 mm is
pictured on a screen of 102 x 77 cm. Four curved mirrors do all the work, and two flat ones fold
the way to the screen. The light meets the screen at a slant of 51 degrees in the middle. The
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
- Stop: surface 5, diameter 45.1.
- Aperture: 45.1 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 9.984), (0, -9.984), (13.312, 0), (13.312,
  9.984), (13.312, -9.984).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.3090392 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 47670.865 | -186.1811419 | mirror | curved mirror, surface M1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -4.5189459 | air | stop |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 266.862 | 250.1578399 | mirror | curved mirror, surface M2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 511.833 | -184.6733458 | mirror | curved mirror, surface M3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 0.0004 | 607.4338779 | mirror | curved mirror, surface M4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -243.7242588 | mirror | flat mirror, surface M5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 300 | mirror | flat mirror, surface M6 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | -64340 | -0.9462 | -118.6 | -187.9 |
| x^0 y^1 | 0.2113 | -0.01537 | 0.1197 | -2.058 |
| x^2 y^0 | -9.706000E-04 | -1.508000E-04 | 6.380000E-04 | -8.631000E-04 |
| x^0 y^2 | -0.001863 | -1.841000E-04 | 0.001251 | 0.001908 |
| x^2 y^1 | 7.277000E-06 | 7.947000E-08 | -4.052000E-06 | 5.097000E-06 |
| x^0 y^3 | 5.779000E-06 | 2.548000E-07 | -3.980000E-06 | 6.368000E-06 |
| x^4 y^0 | 1.856000E-08 | 5.091000E-09 | 1.494000E-07 | 2.201000E-09 |
| x^2 y^2 | 1.133000E-07 | 9.101000E-09 | 2.385000E-07 | -5.440000E-08 |
| x^0 y^4 | 9.931000E-08 | 3.779000E-09 | 6.638000E-08 | -2.417000E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -37.079892 | -10.11 | 0 | 0 | decenter first |
| 4 | 0 | -11.8322922 | 0.649 | 0 | 0 | decenter first |
| 6 | 0 | 5.539017 | 0.682 | 0 | 0 | decenter first |
| 8 | 0 | 4.1084771 | -1.663 | 0 | 0 | decenter first |
| 10 | 0 | -434.3523416 | 57.378 | 0 | 0 | decenter first |
| 12 | 0 | 281.6237368 | -78.829 | 0 | 0 | decenter first |
| 14 | 0 | -274.7748359 | -2.937 | 0 | 0 | decenter first |
| 16 | 0 | 5.416 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| theta | angle between the light and the normal of the screen, middle of the picture | object point (0, 0), middle of the stop | 50.85 | deg | 0.05 | printed | TABLE 77 |
| DL | way of the light from the fourth mirror to the screen | object point (0, 0), middle of the stop | 1394.0 | mm | 2 | printed | TABLE 77 |
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 1 | printed | place of the screen in the table |
| y1 | half height of the picture on the screen | object points (0, 9.984) and (0, -9.984), middle of the stop | 384.0 | mm | 5.4 | printed | TABLE 65 |
| x1 | half width of the picture on the screen | object point (13.312, 0), middle of the stop | 512.0 | mm | 18.0 | printed | TABLE 65 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The table prints 0.000 mm for the radius of mirror M4. This is not a flat mirror but a radius
  below 0.0005 mm: together with the conic constant of -187.9 it gives a very flat cone. 0.0004 mm
  was taken here, any other small positive number gives the same mirror. With it the middle of the
  picture lies within 0.2 mm of its place, and the angle and the length of the way agree with
  TABLE 77. With a flat mirror the middle is 128 mm off.
- The patent prints the F-numbers 3 in the width and 4.5 in the height, and no diameter of the
  stop. 45.1 mm was calculated: it gives the F-number 4.5 at the panel in the height. In the width
  the stop would have to be 72 mm wide, an ellipse.
- Check: light from each of the listed points that fills the stop meets on the image within 0.081
  to 0.294 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
