# Eyepiece of a head-worn display, freeform prisms, right eye, 27 mm

- lens: US6795042B1/example-27
- source: US6795042B1
- example: Example 27 in text.md
- type: eyepiece, freeform prisms
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 26.9 in x, 28.0 in y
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
| 1 | sphere | infinity | 32.12 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -109.37 | 6.916011 | 1.5254 / 56.2 | ASS1, light goes in, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -8.7649704 | mirror | FFS1, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -109.37 | 6.916011 | mirror | ASS1, reflection, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -7.8474522 | mirror | FFS1, reflection |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -0.9358637 | air | FFS2, light goes out |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -15.9953558 | 1.5254 / 56.2 | FFS3, light goes in |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 14.2660869 | mirror | FFS4, reflection |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 6.23 | air | FFS5, light goes out |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 2.7422E-05 | -4.1869E-08 |
| 7 | 0 | 2.7422E-05 | -4.1869E-08 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^1 |  |  |  | -0.0033381 |  |  |
| x^0 y^2 | -0.010227 | -0.010227 | 0.035702 | -0.025575 | 0.018127 | -0.019644 |
| x^0 y^3 | -3.0318E-05 | -3.0318E-05 | -0.0098201 | -0.0058721 | -2.4676E-04 |  |
| x^0 y^4 | 1.0604E-06 | 1.0604E-06 | 9.8827E-04 | 4.7815E-04 | -3.0929E-07 | 5.1524E-04 |
| x^0 y^5 | 1.4283E-07 | 1.4283E-07 |  |  |  |  |
| x^2 y^0 | -0.011126 | -0.011126 | 0.036878 | -0.10254 | 0.023287 | -0.01998 |
| x^2 y^1 | -6.0588E-05 | -6.0588E-05 | -0.020106 | -0.020239 | -4.0703E-04 |  |
| x^2 y^2 | 1.1105E-05 | 1.1105E-05 | -0.0019983 |  | 3.1178E-05 | 4.0095E-04 |
| x^2 y^3 | 1.5498E-07 | 1.5498E-07 |  |  |  |  |
| x^4 y^0 | 7.9055E-06 | 7.9055E-06 | 0.002101 | 0.0010962 | 1.947E-05 | 1.8913E-04 |
| x^4 y^1 | 2.8597E-07 | 2.8597E-07 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 6.56 | 2.57 | 0 | 0 | decenter first |
| 4 | 0 | -6.4463705 | 20.97 | 0 | 0 | decenter first |
| 6 | 0 | 3.5443184 | -20.97 | 0 | 0 | decenter first |
| 8 | 0 | -6.4463705 | 20.97 | 0 | 0 | decenter first |
| 10 | 0 | 19.465721 | 48.45 | 0 | 0 | decenter first |
| 12 | 0 | -0.4528346 | 12.74 | 0 | 0 | decenter first |
| 14 | 0 | -7.1611097 | -49.04 | 0 | 0 | decenter first |
| 16 | 0 | 4.3251549 | -35.69 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 56.2 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.009 from the middle of the display. The optical path from the display to
  the eye prism is 56.2, printed 56.2. A field of 10 degrees in x lands 4.20 from the middle in x,
  and one of 7.5 degrees in y 3.53 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil have an rms size of 0.003 in the middle of the display and at most 0.196 at
  the ends of the axes and in one corner.
- The edge in x would be sharper with a ten times smaller C_11 (x⁴) of FFS2. This does not prove a
  misprint, so the table is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
