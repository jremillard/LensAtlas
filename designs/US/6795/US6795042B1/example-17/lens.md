# Eyepiece of a head-worn display, freeform prisms, right eye, 26 mm

- lens: US6795042B1/example-17
- source: US6795042B1
- example: Example 17 in text.md
- type: eyepiece, freeform prisms
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 26.2 in x, 23.4 in y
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
| 1 | sphere | infinity | 39.11 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -95.45 | 7.1684878 | 1.5254 / 56.2 | ASS1, light goes in, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.5525151 | mirror | FFS1, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -95.45 | 6.2354059 | mirror | ASS1, reflection, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 15.846308 | air | FFS2, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -5.1645674 | 1.5254 / 56.2 | FFS3, light goes in |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 5.1421598 | mirror | FFS4, reflection |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 18.6298215 | air | FFS3, light goes out |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -6.574E-08 | 1.3849E-09 |
| 7 | 0 | -6.574E-08 | 1.3849E-09 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^0 y^2 | -0.010412 | 6.2696E-04 | -0.0093217 | 0.011772 | -0.0093217 |
| x^0 y^3 | 2.8787E-05 | 0.0020287 | -9.4736E-04 | -1.8206E-04 | -9.4736E-04 |
| x^0 y^4 | -2.6208E-06 | -6.507E-05 | -4.9359E-05 | -1.3202E-05 | -4.9359E-05 |
| x^0 y^5 | 1.4876E-08 |  |  |  |  |
| x^2 y^0 | -0.010306 | -0.0075538 | -0.076923 | -0.011587 | -0.076923 |
| x^2 y^1 | 2.0096E-05 | 0.0013858 | 0.003876 | 0.0010849 | 0.003876 |
| x^2 y^2 | -2.3996E-06 | -1.535E-04 | 6.5675E-04 | 1.7195E-04 | 6.5675E-04 |
| x^2 y^3 | 1.1907E-08 |  |  |  |  |
| x^4 y^0 | -7.7967E-07 | 8.0303E-05 | -7.2844E-04 | -5.4651E-04 | -7.2844E-04 |
| x^4 y^1 | -6.0108E-08 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 9.05 | -10.7 | 0 | 0 | decenter first |
| 4 | 0 | -10.320392 | 32.05 | 0 | 0 | decenter first |
| 6 | 0 | 4.9433891 | -32.05 | 0 | 0 | decenter first |
| 8 | 0 | 8.9784026 | -82.28 | 0 | 0 | decenter first |
| 10 | 0 | -15.29449 | -121.08 | 0 | 0 | decenter first |
| 12 | 0 | -0.8902494 | 1.35 | 0 | 0 | decenter first |
| 14 | 0 | 1.0116783 | -1.35 | 0 | 0 | decenter first |
| 16 | 0 | -8.1885684 | -145.94 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 57.7 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.000 from the middle of the display. The optical path from the display to
  the eye prism is 57.7, printed 57.7. A field of 10 degrees in x lands 4.59 from the middle in x,
  and one of 7.5 degrees in y 3.26 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil have an rms size of 0.019 in the middle of the display and at most 0.045 at
  the ends of the axes and in one corner.
- The edge in x would be sharper with a ten times smaller C_11 (x⁴) of FFS2. This does not prove a
  misprint, so the table is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
