# Eyepiece of a head-worn display, freeform prisms, right eye, 25 mm

- lens: US6795042B1/example-20
- source: US6795042B1
- example: Example 20 in text.md
- type: eyepiece, freeform prisms
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.1 in x, 23.2 in y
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
| 1 | sphere | infinity | 30.44 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -78.87 | 7.015058 | 1.5254 / 56.2 | ASS1, light goes in, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -13.5501602 | mirror | FFS1, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -78.87 | 2.358072 | mirror | ASS1, reflection, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 1.4438016 | air | FFS2, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -27.0224137 | 1.5254 / 56.2 | FFS3, light goes in |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 17.935113 | mirror | FFS4, reflection |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -18.27 | mirror | FFS5, reflection |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 5 | air | FFS6, light goes out |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 6.3888E-06 | -6.7614E-09 |
| 7 | 0 | 6.3888E-06 | -6.7614E-09 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^2 | -0.012744 | 0.022437 | 0.0017719 | 0.014974 | 0.0042398 | 0.031372 |
| x^0 y^3 | -8.6079E-05 | -0.0014147 | 0.0087223 | -3.3021E-05 |  |  |
| x^0 y^4 | -3.9837E-06 | -1.8265E-05 | -1.7955E-04 | 5.6476E-06 | 7.8122E-06 | -4.3706E-04 |
| x^0 y^5 | 8.4257E-08 |  |  |  |  |  |
| x^2 y^0 | -0.01382 | -0.048112 | -0.024894 | 0.01451 | -0.0050177 | 0.066144 |
| x^2 y^1 | -5.9146E-05 | 0.012629 | 0.01303 | 6.3447E-05 |  |  |
| x^2 y^2 | -3.9389E-06 | -0.0042802 | 0.0020937 | 1.3268E-05 | 1.7182E-05 | -2.1336E-04 |
| x^2 y^3 | 2.5646E-07 |  |  |  |  |  |
| x^4 y^0 | -1.5009E-06 | 0.0011201 | -0.0025693 | 6.734E-06 | 1.3297E-05 | 5.407E-04 |
| x^4 y^1 | 9.5456E-08 |  |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 13.06 | -4.48 | 0 | 0 | decenter first |
| 4 | 0 | -13.780057 | 34.22 | 0 | 0 | decenter first |
| 6 | 0 | 7.4494402 | -34.22 | 0 | 0 | decenter first |
| 8 | 0 | 4.6199238 | -69.85 | 0 | 0 | decenter first |
| 10 | 0 | -0.2596861 | 176.63 | 0 | 0 | decenter first |
| 12 | 0 | 4.2816885 | 31.57 | 0 | 0 | decenter first |
| 14 | 0 | -0.3891283 | 46.13 | 0 | 0 | decenter first |
| 16 | 0 | 0 | -180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 99.4 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.008 from the middle of the display. The optical path from the display to
  the eye prism is 99.4, printed 99.4. A field of 10 degrees in x lands 4.53 from the middle in x,
  and one of 7.5 degrees in y 3.29 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil have an rms size of 0.003 in the middle of the display and at most 0.044 at
  the ends of the axes and in one corner.
- The table was read by an AI from the text of the patent and traced before it was taken.
