# Eyepiece of a head-worn display, prisms with a path in three dimensions, right eye, 14 mm

- lens: US6464361B2/example-3
- source: US6464361B2
- example: Example 3, right eye, in text.md
- type: eyepiece, freeform prisms
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 14.3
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
| 1 | sphere | infinity | 28.44 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -368.45 | 8.9062253 | 1.5254 / 56.2 | ASS1, light goes in, asphere |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.298102 | mirror | FFS1, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -368.45 | 11.5248865 | mirror | ASS1, reflection, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | -48.92 | 0 | air | ASS2, light goes out, asphere |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 4.0029217 | air | flat reference plane, nothing there |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 14.9951225 | 1.5254 / 56.2 | FFS2, light goes in |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -30.5828107 | mirror | FFS3, reflection |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -24.6194873 | mirror | FFS4, reflection |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -34.5961401 | mirror | FFS5, reflection |
| 20 | coordinate break |  | 0 |  |  |
| 21 | even asphere | -30 | 2.0084798 | air | ASS3, light goes out, asphere |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 4.5583E-07 | -1.5145E-10 |
| 7 | 0 | 4.5583E-07 | -1.5145E-10 |
| 9 | 0 | 2.9667E-06 | 0 |
| 21 | 0 | 4.213E-05 | 0 |

| term | surface 5 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^0 y^2 | -0.0064478 | 0.0017363 | -0.0021496 | -0.003824 | -0.006015 |
| x^0 y^3 | 3.8267E-05 |  | -1.4806E-04 | 2.7338E-05 | -2.2276E-05 |
| x^0 y^4 | 9.3753E-07 |  | 4.5731E-05 | 1.2398E-06 | -6.2018E-07 |
| x^0 y^5 | 4.5123E-08 |  | 3.9019E-06 | -1.793E-08 | 2.0644E-09 |
| x^1 y^1 |  | 0.0043957 | -0.0022633 | -4.4423E-04 | -6.4826E-06 |
| x^1 y^2 |  |  | 1.2164E-04 | 3.0205E-06 | 7.0993E-06 |
| x^1 y^3 |  |  | 3.4678E-05 | -1.0329E-06 | -4.5097E-07 |
| x^2 y^0 | -0.0074375 | 0.012113 | 0.0027585 | -0.0038824 | -0.0077644 |
| x^2 y^1 | 3.6852E-05 |  | 2.4352E-05 | 1.9357E-05 | -1.6971E-05 |
| x^2 y^2 | 2.5929E-06 |  | 3.7744E-06 | 1.5047E-06 | -7.3208E-07 |
| x^2 y^3 | 2.3475E-08 |  | 1.0242E-07 | 1.3303E-07 | 5.0804E-09 |
| x^3 y^0 |  | -6.7274E-05 | -1.298E-05 | 8.2712E-06 | 3.1011E-06 |
| x^3 y^1 |  |  | 3.4083E-06 | -1.8579E-07 | -3.1221E-07 |
| x^3 y^2 |  |  | 1.9182E-07 | 1.6212E-07 | 9.647E-09 |
| x^4 y^0 | 1.2477E-06 |  | -3.1978E-06 | 1.745E-07 | 8.3257E-08 |
| x^4 y^1 | 2.7365E-08 |  | 1.006E-07 | 5.3323E-08 | 3.5107E-08 |
| x^5 y^0 |  |  | 1.9178E-07 | -8.5732E-09 | -3.2268E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.33 | -16.2 | 0 | 0 | decenter first |
| 4 | 0 | -9.3458468 | 28.67 | 0 | 0 | decenter first |
| 6 | 0 | 3.9271348 | -28.67 | 0 | 0 | decenter first |
| 8 | 0 | 12.105317 | -65.18 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 29.42 | 0 | 0 | decenter first |
| 12 | 0 | -0.0042583 | 0 | 0 | 0 | decenter first |
| 14 | 0 | 0.0002112 | 10.53 | -45.99 | 17.57 | decenter first |
| 16 | 32.664405 | -1.7560548 | 159.95055 | 76.823972 | 169.57893 | decenter first |
| 18 | 12.265227 | 7.9971706 | -148.95064 | 32.992563 | 40.870822 | decenter first |
| 20 | 2.0771398 | 8.44376 | -169.07707 | -7.5097726 | 75.496846 | decenter first |
| 22 | 0 | -0.002986 | 0 | 0 | 15.73 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| height_x+ | height x of the central ray on the display | field angle 17.5 deg in x | 4.45 | mm | 0.25 | printed | display of 8.9 x 6.7 in text.md |
| height_x- | height x of the central ray on the display | field angle -17.5 deg in x | -4.45 | mm | 0.25 | printed | display of 8.9 x 6.7 in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The place and the angles of each face are printed as shifts and as turns about three axes. The
  central ray lands 0.00 from the middle of the display. The fields of ±17.5 degrees in x land at
  4.43 and -4.43, those of ±13.3 degrees in y at -3.42 and 3.41; half the printed size of the
  display is 4.45 and 3.35. The rms size of the beams is 0.012 to 0.029.
- The scanned text mixes up the digits 6 and 8: "C_8" printed in the place of C_6 (y²) is C_6 (face
  FFS2).
- FFS3: C_5 (x y) is printed as +2.2633E-03 for the right eye and -2.2633E-03 for the left. FFS5:
  C_4 (x²) is printed as +7.7644E-03. Both are negative: only then are the beams sharp, 0.02 instead
  of 4.
- FFS3: C_13 (x² y²) is printed as 3.7744E-05 for the right eye and 3.7744E-06 for the left. The
  second one is used: with it the picture is the same on both sides and the beams are about half as
  wide, with the first one the corner at (17.5, 13.3) is blurred by 0.06.
- The table was read by an AI from the text of the patent and traced before it was taken.
