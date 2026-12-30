# Eyepiece of a head-worn display, freeform prisms, right eye, 26 mm

- lens: US6795042B1/example-16
- source: US6795042B1
- example: Example 16 in text.md
- type: eyepiece, freeform prisms
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.8 in x, 20.8 in y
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
| 1 | sphere | infinity | 32.73 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -61 | 6.707725 | 1.5254 / 56.2 | ASS1, light goes in, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -10.8921359 | mirror | FFS1, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -61 | 4.2022748 | mirror | ASS1, reflection, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 9.8145671 | air | FFS2, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -25.2087687 | 1.5254 / 56.2 | FFS3, light goes in |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 22.2419101 | mirror | FFS4, reflection |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 22.3111564 | mirror | FFS5, reflection |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 4.12 | air | flat face, light goes out |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -2.8485E-06 | 8.907E-09 |
| 7 | 0 | -2.8485E-06 | 8.907E-09 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^0 y^2 | -0.012499 | -0.022053 | -0.0088071 | 0.0088071 | 0.0067124 |
| x^0 y^3 | 3.6893E-05 | -0.0013497 | 7.6086E-05 | -7.6086E-05 | -1.3809E-04 |
| x^0 y^4 | -3.4462E-06 | 3.923E-04 | 1.9455E-06 | -1.9455E-06 | -3.8832E-06 |
| x^0 y^5 | -2.0345E-08 |  |  |  |  |
| x^2 y^0 | -0.012212 | 0.01033 | -0.008536 | 0.008536 | 0.012329 |
| x^2 y^1 | -7.2115E-06 | -8.5243E-05 | 7.1801E-05 | -7.1801E-05 | -3.9501E-05 |
| x^2 y^2 | -3.0073E-06 | -2.604E-04 | 8.2333E-06 | -8.2333E-06 | 3.6302E-06 |
| x^2 y^3 | -4.1364E-08 |  |  |  |  |
| x^4 y^0 | -2.8593E-06 | 1.1148E-04 | 6.3213E-07 | -6.3213E-07 | -1.6628E-06 |
| x^4 y^1 | -1.6344E-09 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 9.84 | 0.88 | 0 | 0 | decenter first |
| 4 | 0 | -10.218186 | 29.73 | 0 | 0 | decenter first |
| 6 | 0 | 5.5467355 | -29.73 | 0 | 0 | decenter first |
| 8 | 0 | 6.3952941 | -36.4 | 0 | 0 | decenter first |
| 10 | 0 | -3.049635 | 127.23 | 0 | 0 | decenter first |
| 12 | 0 | -0.7525824 | -3.42 | 0 | 0 | decenter first |
| 14 | 0 | 8.1098974 | 134.92 | 0 | 0 | decenter first |
| 16 | 0 | 8.0892953 | -43.21 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 119.4 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.006 from the middle of the display. The optical path from the display to
  the eye prism is 119.4, printed 119.4. A field of 10 degrees in x lands 4.60 from the middle in x,
  and one of 7.5 degrees in y 3.27 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil have an rms size of 0.001 in the middle of the display and at most 0.006 at
  the ends of the axes and in one corner.
- The table was read by an AI from the text of the patent and traced before it was taken.
