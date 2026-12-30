# Eyepiece of a head-worn display, freeform prisms, right eye, 25 mm

- lens: US6795042B1/example-24
- source: US6795042B1
- example: Example 24 in text.md
- type: eyepiece, freeform prisms
- elements: 4
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.1 in x, 25.8 in y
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
| 1 | sphere | infinity | 38.77 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -755.72 | 8.4878058 | 1.5254 / 56.2 | ASS1, light goes in, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -15.4988164 | mirror | FFS1, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -755.72 | 3.7691528 | mirror | ASS1, reflection, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 17.8702511 | air | FFS2, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 20.5260291 | mirror | FFS3, reflection |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 10 | -1.07 | 1.74 / 45 | spherical face, light goes in |
| 14 | sphere | -30 | -2.69 | 1.4875 / 70.2 | spherical face, light goes in |
| 15 | sphere | 20 | -2.48 | air | spherical face, light goes out |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -3.0223E-06 | 3.6982E-09 |
| 7 | 0 | -3.0223E-06 | 3.6982E-09 |

| term | surface 5 | surface 9 | surface 11 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^0 y^2 | -0.0091362 | 0.050481 | 0.020822 |
| x^0 y^3 | -4.7998E-05 | 0.0011867 | 2.2274E-05 |
| x^0 y^4 | -1.7387E-06 | 1.58E-04 | 1.7347E-05 |
| x^0 y^5 | 1.5434E-08 |  |  |
| x^2 y^0 | -0.013291 | -0.049441 | 0.021838 |
| x^2 y^1 | 1.301E-05 | -0.0018555 | 1.5599E-04 |
| x^2 y^2 | 1.2388E-06 | 0.0026209 | 3.1039E-05 |
| x^2 y^3 | 3.345E-08 |  |  |
| x^4 y^0 | 3.8631E-06 | -0.0010276 | 1.7287E-05 |
| x^4 y^1 | 4.1889E-07 |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 15.24 | -2.68 | 0 | 0 | decenter first |
| 4 | 0 | -15.643981 | 32.07 | 0 | 0 | decenter first |
| 6 | 0 | 8.750068 | -32.07 | 0 | 0 | decenter first |
| 8 | 0 | 6.9513658 | -80.43 | 0 | 0 | decenter first |
| 10 | 0 | -10.179736 | -131.73 | 0 | 0 | decenter first |
| 12 | 0 | -5.9046531 | -145.16 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 50.1 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.007 from the middle of the display. The optical path from the display to
  the eye prism is 50.1, printed 50.1. A field of 10 degrees in x lands 4.55 from the middle in x,
  and one of 7.5 degrees in y 3.28 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil are sharp in the middle of the display (rms 0.024) and at the ends in y
  (0.035), but blurred at the end in x (0.28). In the corner some rays miss a face. A coefficient of
  the terms in x can be misprinted; which one is not known. The table is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
