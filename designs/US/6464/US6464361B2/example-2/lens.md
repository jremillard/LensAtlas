# Eyepiece of a head-worn display, prisms with a path in three dimensions, right eye, 14 mm

- lens: US6464361B2/example-2
- source: US6464361B2
- example: Example 2, right eye, in text.md
- type: eyepiece, freeform prisms
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 14.2
- half_field_deg: 17.5 in x, 13.3 in y
- wavelength_um: 0.5876
- reading: AI

## Description

Optics of a head-worn display by Olympus. One small display serves both eyes without a half mirror.
The light path is folded in all three directions inside two prisms. The file has the path for the
right eye; behind the reference plane the left one is the same path turned by 180 degrees.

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
- Fields, field angle in deg as (x, y): (0, 0), (17.5, 0), (-17.5, 0), (0, 13.3), (0, -13.3), (17.5,
  13.3).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.8 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -165.42 | 8.2371902 | 1.5254 / 56.2 | ASS1, light goes in, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.9618989 | mirror | FFS1, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -165.42 | 7.8385177 | mirror | ASS1, reflection, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | air | FFS2, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 2.3776038 | air | flat reference plane, nothing there |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 9.6185498 | 1.5254 / 56.2 | FFS3, light goes in |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -14.1421356 | mirror | FFS4, reflection |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -6.4907995 | mirror | FFS5, reflection |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -6.4615906 | mirror | FFS6, reflection |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | -9.615268 | mirror | FFS7, reflection |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | -1.8614134 | air | flat face, light goes out |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -5.2477E-07 | 5.989E-10 |
| 7 | 0 | -5.2477E-07 | 5.989E-10 |

| term | surface 5 | surface 9 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^2 | -0.008802 | -0.0056446 | 0.036634 | 0.0078829 | 0.0066243 | -0.015233 | -0.0016696 |
| x^0 y^3 | 4.5192E-05 | -2.8905E-05 |  |  |  |  |  |
| x^0 y^4 | -1.498E-06 |  |  |  |  |  |  |
| x^0 y^5 | 4.9912E-08 |  |  |  |  |  |  |
| x^1 y^2 |  |  |  | 2.3703E-04 | -1.7459E-04 | -8.0694E-05 |  |
| x^2 y^0 | -0.0090776 | -2.522E-04 | 0.0043215 | -0.003725 | -0.0020794 | -0.01199 | -8.9616E-04 |
| x^2 y^1 | 2.4862E-05 | 6.9828E-05 |  |  |  |  |  |
| x^2 y^2 | -2.2393E-06 | 1.1521E-05 |  |  |  |  |  |
| x^2 y^3 | 7.3888E-08 | -2.0288E-06 |  |  |  |  |  |
| x^3 y^0 |  |  |  | -1.7314E-05 | -1.3561E-05 | -1.2519E-04 |  |
| x^4 y^0 | -1.1138E-06 | 7.7931E-06 |  |  |  |  |  |
| x^4 y^1 | 6.2564E-09 | -5.3841E-08 |  |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.22 | -18.61 | 0 | 0 | decenter first |
| 4 | 0 | -9.5057192 | 31.08 | 0 | 0 | decenter first |
| 6 | 0 | 3.8888269 | -31.08 | 0 | 0 | decenter first |
| 8 | 0 | 9.0518308 | -66.95 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 27.86 | 0 | 0 | decenter first |
| 12 | 0 | 0.0005657 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -0.0003612 | 0 | -45 | 0 | decenter first |
| 16 | 14.142136 | 0 | -106.32495 | 15.699857 | 47.26579 | decenter first |
| 18 | 15.677284 | -0.0002045 | 180 | 45 | 180 | decenter first |
| 20 | -2.6764784 | -0.0032569 | 125.9201 | -13.658207 | 161.94615 | decenter first |
| 22 | 0 | 13.892805 | 38.1 | 0 | 0 | decenter first |
| 24 | 0 | 0.0063286 | 0 | 0 | 90 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| height_x+ | height x of the central ray on the display | field angle 17.5 deg in x | 4.45 | mm | 0.25 | printed | display of 8.9 x 6.7 in text.md |
| height_x- | height x of the central ray on the display | field angle -17.5 deg in x | -4.45 | mm | 0.25 | printed | display of 8.9 x 6.7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The place and the angles of each face are printed as shifts and as turns about three axes. The
  central ray lands 0.31 from the middle of the display. The fields of ±17.5 degrees in x land at
  4.40 and -4.46, those of ±13.3 degrees in y at -3.59 and 3.38; half the printed size of the
  display is 4.45 and 3.35. The rms size of the beams is 0.042 to 0.135.
- The scanned text mixes up the digits 6 and 8: "C_8" printed in the place of C_6 (y²) is C_6 (face
  FFS7).
- FFS1: C_11 (x⁴) is printed as +1.1138E-06. It is -1.1138E-06 as in example 1, which has the same
  eye prism, and in the table of the left eye.
- The central field lands 0.31 beside the middle of the display, while both ends lie at the right
  place. The table of the left eye gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
