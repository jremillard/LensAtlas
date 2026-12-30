# Imaging lens for near objects, 14 elements, 44.32 mm

- lens: US10162163B2/example-2
- source: US10162163B2
- example: Example 2, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.32
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 10 aspheric surfaces. The focal length is 44.32 mm. It images an
object 60.0 mm in front of it with a magnification of -0.43. The numerical aperture on the side of
the object is 0.09.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.09.
- Field: image heights up to 21.68.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 377.433 | 16.86 | 1.91082 / 35.25 |  |
| 2 | -237.98 | 2.98 | air |  |
| 3 | -1694.134 | 9.85 | 1.91082 / 35.25 |  |
| 4 | -202.477 | 39.72 | air |  |
| 5 | -42.627 | 1.5 | 1.5836 / 30.33 | asphere |
| 6 | 45.039 | 7.96 | air | asphere |
| 7 | 43.331 | 9.99 | 1.497 / 81.61 |  |
| 8 | -56.813 | 17.24 | air |  |
| 9 | -361.698 | 4.32 | 1.84666 / 23.78 |  |
| 10 | -33.358 | 1.5 | 1.72047 / 34.71 |  |
| 11 | 52.546 | 1.73 | air |  |
| 12 | infinity | -1.44 | air | stop |
| 13 | 29.222 | 6.56 | 1.53366 / 55.96 | asphere |
| 14 | -29.001 | 0.14 | air | asphere |
| 15 | -35.383 | 1.5 | 1.72047 / 34.71 |  |
| 16 | 43.11 | 5.04 | 1.618 / 63.33 |  |
| 17 | -105.508 | 3.04 | air |  |
| 18 | 46.444 | 6.28 | 1.497 / 81.61 | asphere |
| 19 | -95.376 | 0.66 | air | asphere |
| 20 | 26.957 | 5.94 | 1.72 / 43.69 |  |
| 21 | 74.146 | 1.26 | air |  |
| 22 | 80.705 | 1.67 | 1.58313 / 59.38 |  |
| 23 | 17.871 | 11.59 | air |  |
| 24 | -54.446 | 4.5 | 1.53366 / 55.96 | asphere |
| 25 | -35.275 | 10.96 | air | asphere |
| 26 | -23.921 | 5 | 1.53366 / 55.96 | asphere |
| 27 | 189.88 | 2.65 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 29 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 2.75959E-06 | -2.04244E-09 | 0 |
| 6 | -4.08 | 1.32287E-05 | -1.86495E-09 | 0 |
| 13 | 0 | -5.34344E-06 | 6.00899E-09 | 0 |
| 14 | 0.114 | 1.07687E-05 | 1.85906E-09 | 0 |
| 18 | -1.062 | 3.56994E-06 | -1.2292E-09 | 0 |
| 19 | -16.18 | -4.68878E-06 | 1.3874E-08 | 0 |
| 24 | 4.377 | -2.82666E-05 | 0 | 0 |
| 25 | 0 | -1.92952E-05 | 0 | 0 |
| 26 | 0.41 | 9.98299E-06 | 6.95543E-09 | 0 |
| 27 | 0 | -2.11662E-05 | 1.18435E-08 | -5.36504E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.32 | mm | 0.177 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.43 |  | 0.0086 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
