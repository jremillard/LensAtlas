# Eyepiece of a head-worn display, freeform prisms, right eye, 26 mm

- lens: US6795042B1/example-18
- source: US6795042B1
- example: Example 18 in text.md
- type: eyepiece, freeform prisms
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 26.0 in x, 24.1 in y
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
| 1 | sphere | infinity | 36 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -99.17 | 8.4448454 | 1.5254 / 56.2 | ASS1, light goes in, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -14.2375503 | mirror | FFS1, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -99.17 | 4.8560644 | mirror | ASS1, reflection, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2.2141821 | air | FFS2, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -18.6379331 | 1.5254 / 56.2 | FFS3, light goes in |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 16.2412375 | mirror | FFS4, reflection |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -6.77 | air | FFS5, light goes out |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -5.1344E-06 | 5.456E-09 |
| 7 | 0 | -5.1344E-06 | 5.456E-09 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^0 y^2 | -0.011018 | -0.0038808 | -0.03946 | 0.017719 | 0.0046836 |
| x^0 y^3 | -4.6829E-06 | 0.0048858 | 0.009164 | 2.2345E-04 |  |
| x^0 y^4 | -2.2505E-06 | -6.0291E-04 | 0.0016706 | -1.4916E-06 |  |
| x^0 y^5 | 2.6833E-08 |  |  |  |  |
| x^2 y^0 | -0.013402 | -0.019489 | -0.086443 | 0.019984 | -0.010029 |
| x^2 y^1 | 2.9828E-06 | 0.0048522 | 0.0080248 | 2.272E-04 |  |
| x^2 y^2 | -3.1115E-06 | -7.73E-04 | 0.0014493 | 2.3412E-05 |  |
| x^2 y^3 | 1.1084E-07 |  |  |  |  |
| x^4 y^0 | -2.4079E-06 | 1.8575E-04 | -6.2318E-05 | 6.1407E-06 |  |
| x^4 y^1 | 1.0452E-07 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 12.74 | -2.52 | 0 | 0 | decenter first |
| 4 | 0 | -13.494354 | 31.39 | 0 | 0 | decenter first |
| 6 | 0 | 7.1207558 | -31.39 | 0 | 0 | decenter first |
| 8 | 0 | 7.7639963 | -72.08 | 0 | 0 | decenter first |
| 10 | 0 | -0.8837408 | -172.02 | 0 | 0 | decenter first |
| 12 | 0 | 2.967617 | 30.92 | 0 | 0 | decenter first |
| 14 | 0 | -3.6171543 | -144.3 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 62.5 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.009 from the middle of the display. The optical path from the display to
  the eye prism is 62.5, printed 62.5. A field of 10 degrees in x lands 4.35 from the middle in x,
  and one of 7.5 degrees in y 3.36 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil have an rms size of 0.002 in the middle of the display and at most 0.016 at
  the ends of the axes and in one corner.
- The table was read by an AI from the text of the patent and traced before it was taken.
