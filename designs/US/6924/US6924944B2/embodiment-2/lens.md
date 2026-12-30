# Zoom finder with two mirrors that change their shape, middle position

- lens: US6924944B2/embodiment-2
- source: US6924944B2
- example: Example 2, standard state, in text.md
- type: viewfinder, zoom, variable-shape mirrors
- elements: 7
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.31, the objective
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus in which no lens moves. Two mirrors that turn the path by 90 degrees
change their shape: this makes the zoom, and it sets the focus for the eye. A negative and a
positive lens group throw a small picture just in front of a roof prism, and one lens shows it to
the eye. The file has the middle position, called standard state.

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

- Object at a distance of 3000 from surface 1.
- Stop: surface 21.
- F-number: not given in the text. No expected value depends on it. Use F/8 for drawings.
- Fields, field angle in deg as (x, y): (0, 0), (7.5, 0), (0, 6).
- Image plane: none, the light leaves the finder for the eye. The last surface is the pupil of the
  eye.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | reference plane |
| 2 | sphere | -51.03 | 1.5 | 1.7552 / 27.6 | lens group G1 |
| 3 | sphere | -20.97 | 0.1 | air | lens group G1 |
| 4 | sphere | 20.22 | 1 | 1.5322 / 66 | lens group G1 |
| 5 | sphere | 5.46 | 13.84 | air | lens group G1 |
| 6 | sphere | 21.43 | 3.09 | 1.7276 / 28.8 | lens group G2 |
| 7 | sphere | 9.97 | 0.43 | air | lens group G2 |
| 8 | sphere | 13.02 | 2.89 | 1.5947 / 55.3 | lens group G2 |
| 9 | sphere | -10.7 | 9.66 | air | lens group G2 |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -7.3910363 | mirror | variable-shape mirror DM1 |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -10.0333317 | mirror | variable-shape mirror DM2 |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | 10.81 | 29.1 | 1.5254 / 55.8 | roof prism, curved front face |
| 16 | sphere | infinity | 1.36 | air | roof prism, back face |
| 17 | even asphere | 9.68 | 2.1 | 1.4923 / 57.6 | eyepiece lens, asphere |
| 18 | sphere | 125.27 | 2.29 | air | eyepiece lens |
| 19 | sphere | infinity | 1.2 | 1.4924 / 57.6 | filter |
| 20 | sphere | infinity | 13.41 | air | filter |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 1.381 | -4.797E-04 | 6.4148E-06 | -4.8204E-07 | 4.6512E-09 |

| term | surface 11 | surface 13 |
|---|---|---|
| K | 0 | 0 |
| x^0 y^2 | 7.3554E-04 | 0.0014406 |
| x^0 y^3 | 2.0535E-05 | -5.7879E-05 |
| x^0 y^4 | 2.3196E-05 | -4.7791E-05 |
| x^2 y^0 | 6.362E-04 | 0.0025727 |
| x^2 y^1 | 2.6463E-05 | -6.513E-05 |
| x^2 y^2 | 9.2505E-05 | -5.8866E-04 |
| x^3 y^2 |  | 2.0289E-04 |
| x^4 y^0 | 5.5902E-05 | -1.5142E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 10 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 12 | 0 | 3.0614675 | -135 | 0 | 0 | decenter first |
| 14 | 0 | 4.1559421 | -157.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the objective | surfaces up to the front face of the prism, mean of x and y | 17.31 | mm | 0.35 | printed | embodiment 2 in text.md |
| diopter | convergence of the light at the eye | object at the given distance, pupil of 2 mm | -4 | 1/m | 1 | printed | embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirrors have other shapes at the ends of the zoom range. Their terms, first for DM1 and then
  for DM2, are: wide end x^0 y^2 7.4976E-03 and -1.0889E-02, x^0 y^3 2.5429E-04 and -4.4715E-04, x^0
  y^4 -2.9993E-04 and -1.1450E-04, x^2 y^0 8.9058E-03 and -1.0327E-02, x^2 y^1 6.2420E-04 and
  -1.0795E-03, x^2 y^2 -9.2481E-04 and -1.0490E-03, x^3 y^2 0.0000E+00 and 2.0289E-04, x^4 y^0
  -8.0571E-04 and -5.6857E-04; telephoto end x^0 y^2 -2.8274E-03 and 1.5324E-02, x^0 y^3 -2.7664E-04
  and 9.9575E-04, x^0 y^4 1.4609E-05 and -1.5372E-04, x^2 y^0 -1.1120E-03 and 1.2609E-02, x^2 y^1
  -9.6709E-04 and 2.2295E-03, x^2 y^2 -4.6921E-04 and 1.1999E-03, x^3 y^2 0.0000E+00 and 2.0289E-04,
  x^4 y^0 -1.6108E-04 and 2.3993E-04.
- Focal lengths of the objective with the front face of the prism, calculated in x and y: 13.62 and
  12.94 at the wide end, 17.63 and 17.35 in the middle, 21.17 and 22.33 at the telephoto end. The
  patent prints 13.24, 17.31 and 22.50.
- The light leaves for the eye with -4.4 to -5 diopters over the field in the middle position,
  printed -4.
- The roof prism turns the picture upright; the file has it straight.
- Example 1 has the same lenses with other mirror shapes for -0.5 diopters. Its middle position and
  that of example 3 are missing in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
