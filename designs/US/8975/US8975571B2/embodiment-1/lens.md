# Off-axis three-mirror telescope, freeform, 136.7 mm, 100 mm aperture

- lens: US8975571B2/embodiment-1
- source: US8975571B2
- example: Tables 1 and 2 in text.md
- type: off-axis camera, mirrors
- elements: 3
- surfaces: freeform XY polynomial, even asphere, mirror, tilted
- materials: mirrors
- configurations: 1
- object: infinity
- focal_length_mm: 136.719
- wavelength_um: 10
- reading: AI

## Description

An off-axis camera with three mirrors and no obstruction, for infrared light. By Tsinghua University, from the
patent "Off-axial three-mirror system". The first and the third mirror are freeform surfaces that share one
vertex, so both can be cut on one block of metal in one step and need no alignment. The aperture is
very large: 100 mm at 137 mm focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter 100.
- Fields, field angle in deg as (x, y): (0, -10), (0, -8.5), (0, -11.5), (2, -10), (2, -8.5), (2,
  -11.5).
- Wavelengths: 10 um. The main one is 10 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | 361.89 | -133.7 | mirror | primary mirror 102 |
| 2 | even asphere | -166.561 | 133.7 | mirror | secondary mirror 104 |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | -188.938 | 0 | mirror | tertiary mirror 106 |
| 5 | coordinate break |  | -133.7 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity |  |  | image |

| surface | K | A4 |
|---|---|---|
| 2 | 3.424 | 1.956E-08 |

| term | surface 1 | surface 4 |
|---|---|---|
| K | -0.481 | 0.305 |
| x^1 y^0 | -4.476E-07 | -3.908E-07 |
| x^0 y^1 | -0.04904 | 0.07408 |
| x^2 y^0 | -0.002247 | 2.62E-05 |
| x^1 y^1 | 1.69E-09 | -1.176E-09 |
| x^0 y^2 | -0.002348 | 0.0001272 |
| x^3 y^0 | -1.374E-12 | -1.707E-12 |
| x^2 y^1 | 5.312E-07 | 7.241E-07 |
| x^1 y^2 | -3.204E-12 | -6.562E-12 |
| x^0 y^3 | 4.731E-07 | 6.047E-07 |
| x^4 y^0 | -1.724E-09 | 1.591E-09 |
| x^3 y^1 | 1.327E-14 | 3.267E-14 |
| x^2 y^2 | -3.698E-09 | 2.011E-09 |
| x^1 y^3 | 2.308E-14 | -6.012E-14 |
| x^0 y^4 | -2.122E-09 | 1.207E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -10 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 10 | 0 | 0 | tilts first |
| 6 | 0 | 0 | 5.292 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | image shift in x of the chief ray of the central field over the change of the tangent of the x field angle, for small angles | 136.719 | mm | 1.4 | printed | text.md |

## Printed but not compared

- Mirror sizes: primary 140 mm × 140 mm, tertiary 140 mm × 120 mm.
- A plot of the modulation transfer function: above 0.6 at 20 line pairs per mm.

## Notes

- The text gives the size of the tilts, 10 and -5.292 degrees, "from the z axis to the y axis", but
  not which way the y axis points. All four choices were traced with all combinations of the values
  below. Only this one gives a sharp picture: the beams of the six fields meet within
  0.0134 mm (rms) with the full aperture. The next best one is 25 times worse.
- The patent does not say from which direction the light comes. With the center at about 10 degrees
  from the axis the picture is sharpest and the focal length is the printed one (136.66 and 136.719),
  and the beam passes beside the secondary mirror. The field of 3° × 4° then covers 9.7 mm in x.
- The later patent of the same family, US9250428B2, prints two terms differently: x^0 y^4 of the
  primary mirror with a plus sign, and x^2 y^2 of the tertiary mirror as 2.011E-08. With either of
  them the picture is blurred by 0.3 mm or more, so the values of this patent are right.
- The stop is not printed. The secondary mirror is a circle of 55 mm. With the beams aimed at its
  middle, the full aperture of 100 mm fills a circle of 55.0 mm on it at every field, so it is the
  stop. The picture is then 9.7 mm × 7.4 mm large; the sensor is printed as 9.6 mm × 7.2 mm.
- The wavelength is not given. The spots fit a camera for infrared light of about 10 um; no expected
  value depends on it.
- The second example of the patent (tables 3 and 4, 64 degrees wide) is left out. Several signs or
  powers of ten in its tables are wrong in the text: with the sign of x^2 y^0 of the primary mirror
  changed and x^4 y^0 ten times smaller it comes close, but the beams still miss by 0.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
