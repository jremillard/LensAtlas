# Imaging lens for near objects, 14 elements, 44.83 mm

- lens: US10162163B2/example-1
- source: US10162163B2
- example: Example 1, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.83
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 10 aspheric surfaces. The focal length is 44.83 mm. It images an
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
- Field: image heights up to 21.67.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 290.23 | 16.85 | 1.91082 / 35.25 |  |
| 2 | -286.471 | 1.5 | air |  |
| 3 | -4871.735 | 9.9 | 1.91082 / 35.25 |  |
| 4 | -219.148 | 41.06 | air |  |
| 5 | -41.687 | 1.5 | 1.5836 / 30.33 | asphere |
| 6 | 46.368 | 8.17 | air | asphere |
| 7 | 44.4 | 9.66 | 1.497 / 81.61 |  |
| 8 | -55.892 | 15.38 | air |  |
| 9 | -323.128 | 4.44 | 1.84666 / 23.78 |  |
| 10 | -32.362 | 1.5 | 1.72047 / 34.71 |  |
| 11 | 53.552 | 1.68 | air |  |
| 12 | infinity | -1.32 | air | stop |
| 13 | 30.518 | 6.58 | 1.53366 / 55.96 | asphere |
| 14 | -27.831 | 0.18 | air | asphere |
| 15 | -33.267 | 1.5 | 1.72047 / 34.71 |  |
| 16 | 46.956 | 5.22 | 1.618 / 63.33 |  |
| 17 | -83.952 | 4.32 | air |  |
| 18 | 47.816 | 6.84 | 1.497 / 81.61 | asphere |
| 19 | -87.06 | 0.62 | air | asphere |
| 20 | 27.83 | 5.99 | 1.72 / 43.69 |  |
| 21 | 70.475 | 1.26 | air |  |
| 22 | 78.102 | 1.67 | 1.58313 / 59.38 |  |
| 23 | 18.075 | 11.55 | air |  |
| 24 | -49.38 | 4.5 | 1.53366 / 55.96 | asphere |
| 25 | -32.783 | 10.93 | air | asphere |
| 26 | -26.91 | 5 | 1.53366 / 55.96 | asphere |
| 27 | 104.671 | 2.5 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 29 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 2.5778E-06 | -3.39251E-09 | 0 |
| 6 | -5.402 | 1.40958E-05 | -5.92552E-09 | 0 |
| 13 | 0 | -5.14399E-06 | 7.6832E-09 | 0 |
| 14 | 0.357 | 1.27446E-05 | 8.18251E-09 | 0 |
| 18 | -1.248 | 3.36805E-06 | 3.20443E-09 | 0 |
| 19 | -7.306 | -5.2366E-06 | 1.75914E-08 | 0 |
| 24 | -1.685 | -4.14372E-05 | 0 | 0 |
| 25 | 0 | -2.49691E-05 | 0 | 0 |
| 26 | 0.345 | 5.54883E-07 | 2.92551E-09 | 0 |
| 27 | 0 | -2.24294E-05 | 6.07817E-09 | -3.27821E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.83 | mm | 0.179 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.43 |  | 0.0086 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
