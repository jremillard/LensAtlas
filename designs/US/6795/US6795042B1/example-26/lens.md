# Eyepiece of a head-worn display, freeform prisms, right eye, 25 mm

- lens: US6795042B1/example-26
- source: US6795042B1
- example: Example 26 in text.md
- type: eyepiece, freeform prisms
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.3 in x, 23.4 in y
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
| 1 | sphere | infinity | 32.45 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 16.1989878 | 1.5254 / 56.2 | FFS1, light goes in |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -13.808623 | mirror | FFS2, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -6.972673 | air | FFS3, light goes out |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -24.096075 | 1.5254 / 56.2 | FFS4, light goes in |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 18.0653039 | mirror | FFS5, reflection |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 7.7 | air | FFS6, light goes out |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^2 | 3.3796E-04 | -0.0094693 | -0.033694 | -0.040332 | 0.016255 | 0.032175 |
| x^0 y^3 | -1.2581E-04 | -1.3499E-04 | -0.0032678 | 0.001993 | -5.5991E-05 |  |
| x^0 y^4 | 1.4501E-06 | -2.4589E-06 | -3.5647E-04 | 9.9925E-04 | 3.8394E-06 | -1.644E-04 |
| x^0 y^5 |  | -1.8143E-08 |  |  |  |  |
| x^2 y^0 | -0.0062629 | -0.013276 | -0.021469 | -0.11648 | 0.019541 | 0.019172 |
| x^2 y^1 | 3.9666E-04 | -8.4725E-05 | -0.0016179 | -0.0011348 | -1.0516E-05 |  |
| x^2 y^2 | 3.2906E-05 | -2.0112E-06 | -1.7505E-04 | 8.0595E-04 | 1.2743E-05 | -2.6951E-05 |
| x^2 y^3 |  | -4.8328E-08 |  |  |  |  |
| x^4 y^0 | 2.6158E-06 | -2.9102E-06 | -7.9899E-05 | 8.3579E-04 | 4.5526E-06 | 9.6401E-05 |
| x^4 y^1 |  | -4.4244E-09 |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 13.66 | 0 | 0 | decenter first |
| 4 | 0 | 2.5373201 | 20.17 | 0 | 0 | decenter first |
| 6 | 0 | 7.6710841 | 16.63 | 0 | 0 | decenter first |
| 8 | 0 | 2.4234545 | 14.58 | 0 | 0 | decenter first |
| 10 | 0 | 1.2664785 | -20.23 | 0 | 0 | decenter first |
| 12 | 0 | 3.850415 | -44.81 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 78.5 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.020 from the middle of the display. The optical path from the display to
  the eye prism is 78.5, printed 78.5. A field of 10 degrees in x lands 4.37 from the middle in x,
  and one of 7.5 degrees in y 3.42 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil have an rms size of 0.002 in the middle of the display and at most 0.013 at
  the ends of the axes and in one corner.
- The table was read by an AI from the text of the patent and traced before it was taken.
