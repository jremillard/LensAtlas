# Eyepiece of a head-worn display, freeform prisms, right eye, 20 mm

- lens: US6795042B1/example-22
- source: US6795042B1
- example: Example 22 in text.md
- type: eyepiece, freeform prisms
- elements: 3
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 20.4 in x, 17.6 in y
- half_field_deg: 12 in x, 9.1 in y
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
- Fields, field angle in deg as (x, y): (0, 0), (12, 0), (0, 9.1), (0, -9.1), (12, 9.1).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25 | air | stop, pupil of the eye |
| 2 | sphere | infinity | 4.43 | 1.4924 / 107.9 | flat face, light goes in |
| 3 | even asphere | -31.17 | 1.51 | air | ASS1, light goes out, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | -104.32 | 8.054195 | 1.5254 / 56.2 | ASS2, light goes in, asphere |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -12.8349334 | mirror | FFS1, reflection |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | -104.32 | 5.2391104 | mirror | ASS2, reflection, asphere |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0.592052 | air | FFS2, light goes out |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -24.4607308 | 1.5254 / 56.2 | FFS3, light goes in |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 14.2099626 | mirror | FFS4, reflection |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -19.7618323 | mirror | FFS5, reflection |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 2.11 | air | FFS6, light goes out |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -2.3392E-06 | 1.4417E-08 |
| 5 | 0 | -1.116E-05 | 1.3866E-08 |
| 9 | 0 | -1.116E-05 | 1.3866E-08 |

| term | surface 7 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^2 | -0.0097026 | -0.02203 | -0.029318 | 0.0077917 | -0.011004 | 0.0074722 |
| x^0 y^3 | 8.6331E-05 | -0.0020443 | -0.0021511 | 3.2236E-05 | -2.7416E-04 |  |
| x^2 y^0 | -0.011076 | -0.026908 | -0.047273 | 0.013337 | -0.0074443 | 0.0081792 |
| x^2 y^1 | 1.2453E-04 | 0.0030544 | 4.8533E-04 | 5.2903E-06 | -3.4435E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 10.49 | -6.19 | 0 | 0 | decenter first |
| 6 | 0 | -11.525647 | 30.95 | 0 | 0 | decenter first |
| 8 | 0 | 5.7423936 | -30.95 | 0 | 0 | decenter first |
| 10 | 0 | 7.4988081 | -49.16 | 0 | 0 | decenter first |
| 12 | 0 | 0.0931369 | 166.81 | 0 | 0 | decenter first |
| 14 | 0 | 1.1615279 | 30.55 | 0 | 0 | decenter first |
| 16 | 0 | -7.5072141 | 40.94 | 0 | 0 | decenter first |
| 18 | 0 | 5.550323 | 177.05 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 95.7 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.000 from the middle of the display. The optical path from the display to
  the eye prism is 95.7, printed 95.7. A field of 12 degrees in x lands 4.18 from the middle in x,
  and one of 9.1 degrees in y 3.24 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil have an rms size of 0.006 in the middle of the display and at most 0.021 at
  the ends of the axes and in one corner.
- The table was read by an AI from the text of the patent and traced before it was taken.
