# Eyepiece of a head-worn display, freeform prisms, right eye, 25 mm

- lens: US6795042B1/example-21
- source: US6795042B1
- example: Example 21 in text.md
- type: eyepiece, freeform prisms
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 24.7 in x, 22.2 in y
- half_field_deg: 10 in x, 7.5 in y
- wavelength_um: 0.5876
- reading: AI

## Description

Optics of a head-worn display by Olympus. One small display in the middle serves both eyes without a
half mirror. The file has the path for the right eye; the left one is its mirror image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Tilts and shifts: a coordinate break first moves the axes, then turns them about x. The numbers
  are worked out from the places and angles of the patent, which are measured from the middle of the
  pupil. An angle of the patent counts the other way.
- XY terms: they are added to the surface height z, with x and y in mm.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (10, 0), (0, 7.5), (0, -7.5), (10, 7.5).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 31.05 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -93.13 | 7.5409299 | 1.5254 / 56.2 | ASS1, light goes in, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.9031508 | mirror | FFS1, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -93.13 | 4.826481 | mirror | ASS1, reflection, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0.3285117 | air | FFS2, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -23.7142491 | 1.5254 / 56.2 | FFS3, light goes in |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 14.4210225 | mirror | FFS4, reflection |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -18.4890159 | mirror | FFS5, reflection |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 2.22 | air | FFS6, light goes out |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -7.3153E-06 | 1.0465E-08 |
| 7 | 0 | -7.3153E-06 | 1.0465E-08 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^2 | -0.010935 | -0.013001 | -0.013978 | 0.0098479 | -0.011682 | 0.012046 |
| x^0 y^3 | 5.679E-05 | -0.004094 | -0.0036125 | 1.471E-06 | -4.7983E-04 |  |
| x^0 y^4 | -2.5865E-06 | -4.9525E-05 | 2.1472E-04 | 7.9647E-06 | 1.5623E-05 |  |
| x^0 y^5 | 4.8274E-08 |  |  |  |  |  |
| x^2 y^0 | -0.01253 | 0.021276 | -0.077818 | 0.017708 | -0.0032083 | -0.01269 |
| x^2 y^1 | 4.3572E-05 | 0.012698 | 0.0082943 | 4.2747E-05 | -3.8379E-04 |  |
| x^2 y^2 | -5.7024E-06 | -0.0011193 | 0.0016422 | 9.5455E-06 | 2.4146E-05 |  |
| x^2 y^3 | 4.7739E-08 |  |  |  |  |  |
| x^4 y^0 | -4.6759E-06 | 6.8259E-04 | -0.0021473 | 6.0476E-06 | 3.2203E-05 |  |
| x^4 y^1 | 5.1708E-08 |  |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 11.12 | -6.41 | 0 | 0 | decenter first |
| 4 | 0 | -12.14783 | 32.65 | 0 | 0 | decenter first |
| 6 | 0 | 6.1598781 | -32.65 | 0 | 0 | decenter first |
| 8 | 0 | 7.7596702 | -45.96 | 0 | 0 | decenter first |
| 10 | 0 | 0.1143681 | 176.4 | 0 | 0 | decenter first |
| 12 | 0 | -4.1401557 | 13.79 | 0 | 0 | decenter first |
| 14 | 0 | -6.3197319 | 38.87 | 0 | 0 | decenter first |
| 16 | 0 | 5.7471114 | -176.69 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 92.7 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.008 from the middle of the display. The optical path from the display to
  the eye prism is 92.7, printed 92.7. A field of 10 degrees in x lands 4.65 from the middle in x,
  and one of 7.5 degrees in y 3.17 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil have an rms size of 0.004 in the middle of the display and at most 0.025 at
  the ends of the axes and in one corner.
- The table was read by an AI from the text of the patent and traced before it was taken.
