# Eyepiece of a head-worn display, freeform prisms, right eye, 25 mm

- lens: US6795042B1/example-23
- source: US6795042B1
- example: Example 23 in text.md
- type: eyepiece, freeform prisms
- elements: 3
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 24.9 in x, 24.1 in y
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
| 1 | sphere | infinity | 38.14 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -112.57 | 7.0990184 | 1.5254 / 56.2 | ASS1, light goes in, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.5092551 | mirror | FFS1, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -112.57 | 3.909913 | mirror | ASS1, reflection, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 23.9884199 | air | FFS2, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 21.2244638 | mirror | FFS3, reflection |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 9.36 | -2.51 | 1.5254 / 56.2 | spherical face, light goes in |
| 14 | even asphere | 17.18 | -5.59 | air | ASS2, light goes out, asphere |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.2804E-07 | 1.9023E-09 |
| 7 | 0 | 1.2804E-07 | 1.9023E-09 |
| 14 | 0 | -1.1585E-04 | 4.5485E-06 |

| term | surface 5 | surface 9 | surface 11 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^0 y^2 | -0.010721 | 0.038451 | 0.018162 |
| x^0 y^3 | -1.9106E-05 | 0.0057252 | -2.1971E-05 |
| x^0 y^4 | -2.861E-06 | 4.7888E-04 | 7.6542E-06 |
| x^0 y^5 | -5.0012E-09 |  |  |
| x^2 y^0 | -0.010758 | -0.042973 | 0.020862 |
| x^2 y^1 | 7.6154E-05 | 0.0036896 | 1.4311E-04 |
| x^2 y^2 | -5.3415E-06 | -0.0011264 | 2.3775E-05 |
| x^2 y^3 | 2.9234E-08 |  |  |
| x^4 y^0 | 4.9749E-06 | 1.4826E-04 | 1.3347E-05 |
| x^4 y^1 | 1.3623E-07 |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 12.3 | 1.09 | 0 | 0 | decenter first |
| 4 | 0 | -12.497217 | 30.9 | 0 | 0 | decenter first |
| 6 | 0 | 7.0777847 | -30.9 | 0 | 0 | decenter first |
| 8 | 0 | 6.8756222 | -79.12 | 0 | 0 | decenter first |
| 10 | 0 | -13.436983 | -134.81 | 0 | 0 | decenter first |
| 12 | 0 | -4.4393846 | -147.16 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 58.3 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.015 from the middle of the display. The optical path from the display to
  the eye prism is 58.3, printed 58.3. A field of 10 degrees in x lands 4.53 from the middle in x,
  and one of 7.5 degrees in y 3.27 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil have an rms size of 0.021 in the middle of the display and at most 0.136 at
  the ends of the axes and in one corner.
- The table was read by an AI from the text of the patent and traced before it was taken.
