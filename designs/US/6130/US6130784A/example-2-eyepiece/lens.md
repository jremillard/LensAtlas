# Eyepiece of a head-worn display, one freeform prism, 23 mm

- lens: US6130784A/example-2-eyepiece
- source: US6130784A
- example: Numerical example 2, eyepiece optical system, in text.md
- type: eyepiece, freeform prism
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.8
- half_field_deg: 18.5 in x, 14 in y
- wavelength_um: 0.5876
- reading: AI

## Description

A prism with three freeform faces by Olympus. It shows the eye the picture that the relay lens of
the same example makes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Tilts and shifts: a coordinate break first moves the axes, then turns them about x. The numbers
  are worked out from the places and angles of the patent, which are measured from the middle of the
  pupil. An angle of the patent counts the other way.
- XY terms: they are added to the surface height z, with x and y in mm.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (18.5, 0), (0, 14), (0, -14), (18.5, 14).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.68 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 8.1807391 | 1.4922 / 57.5 | FFS1, light goes in |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.0751631 | mirror | FFS2, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 6.7099885 | mirror | FFS1, reflection |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 4.6741744 | air | FFS3, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^2 | -0.0062474 | -0.010023 | -0.0062474 | -0.03479 |
| x^0 y^3 | -1.4826E-04 | -1.0941E-05 | -1.4826E-04 | -6.2877E-04 |
| x^0 y^4 | 3.3675E-06 | 1.0206E-06 | 3.3675E-06 | 3.3287E-04 |
| x^0 y^5 | 1.2932E-07 | -1.4704E-07 | 1.2932E-07 | -4.4324E-06 |
| x^2 y^0 | -0.0057927 | -0.01072 | -0.0057927 | 0.0032951 |
| x^2 y^1 | -2.3205E-05 | -8.8301E-07 | -2.3205E-05 | 0.0012937 |
| x^2 y^2 | 5.0832E-06 | -3.4635E-06 | 5.0832E-06 | 3.1972E-04 |
| x^2 y^3 | 1.4322E-07 | -8.6405E-08 | 1.4322E-07 | -7.3829E-06 |
| x^4 y^0 | 1.1645E-06 | -1.3033E-06 | 1.1645E-06 | -3.709E-05 |
| x^4 y^1 | 5.3113E-08 | 1.0514E-08 | 5.3113E-08 | 1.48E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.33 | -12.79 | 0 | 0 | decenter first |
| 4 | 0 | -9.9478645 | 30.21 | 0 | 0 | decenter first |
| 6 | 0 | 4.4805062 | -30.21 | 0 | 0 | decenter first |
| 8 | 0 | 8.1466898 | -58.39 | 0 | 0 | decenter first |
| 10 | 0 | -0.9742142 | 15.69 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| chief_y | height y of the central ray on the picture plane | central ray of the pupil, field 0 | 0 | mm | 0.06 | printed | the table puts the middle of the picture there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way. The central ray
  lands 0.006 from the middle of the picture. The rms size of the beams is at most 0.040 over the
  field.
- The table was read by an AI from the text of the patent and traced before it was taken.
