# Eyepiece of a head-worn display, freeform prisms, right eye, 25 mm

- lens: US6795042B1/example-25
- source: US6795042B1
- example: Example 25 in text.md
- type: eyepiece, freeform prisms
- elements: 3
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.4 in x, 23.5 in y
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
| 1 | sphere | infinity | 32.96 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -142.3 | 7.8959315 | 1.5254 / 56.2 | ASS1, light goes in, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.6939947 | mirror | FFS1, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -142.3 | 4.6390037 | mirror | ASS1, reflection, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 22.485558 | air | FFS2, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 17.1015272 | mirror | FFS3, reflection |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 24.000638 | mirror | FFS4, reflection |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -7.9459E-06 | 4.5193E-09 |
| 7 | 0 | -7.9459E-06 | 4.5193E-09 |

| term | surface 5 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^2 | -0.0092595 | -0.0083829 | 0.00954 | 0.010692 |
| x^0 y^3 | 4.5249E-05 |  | -1.8587E-05 | -2.5259E-04 |
| x^0 y^4 | -4.4525E-06 |  | 5.7816E-06 | -7.852E-06 |
| x^0 y^5 | 1.2837E-07 |  |  |  |
| x^2 y^0 | -0.015782 | -0.048446 | 0.016543 | -0.0042215 |
| x^2 y^1 | 8.472E-05 |  | -1.0953E-04 | -3.6896E-04 |
| x^2 y^2 | -8.7497E-06 |  | 7.9992E-06 | -1.3516E-05 |
| x^2 y^3 | 1.876E-07 |  |  |  |
| x^4 y^0 | 1.0602E-05 |  | 5.3062E-06 | 5.9277E-06 |
| x^4 y^1 | -5.8969E-08 |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 11.67 | 1.41 | 0 | 0 | decenter first |
| 4 | 0 | -11.92932 | 29.04 | 0 | 0 | decenter first |
| 6 | 0 | 6.596734 | -29.04 | 0 | 0 | decenter first |
| 8 | 0 | 7.0062718 | -35.36 | 0 | 0 | decenter first |
| 10 | 0 | 14.794617 | 168.98 | 0 | 0 | decenter first |
| 12 | 0 | -7.0338302 | -141.42 | 0 | 0 | decenter first |
| 14 | 0 | -6.9946177 | 6.39 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 70.4 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.002 from the middle of the display. The optical path from the display to
  the eye prism is 70.4, printed 70.4. A field of 10 degrees in x lands 4.27 from the middle in x,
  and one of 7.5 degrees in y 3.26 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil have an rms size of 0.006 in the middle of the display and at most 0.127 at
  the ends of the axes and in one corner.
- The table was read by an AI from the text of the patent and traced before it was taken.
