# Imaging lens for near objects, 14 elements, 44.12 mm

- lens: US10162163B2/example-5
- source: US10162163B2
- example: Example 5, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.12
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 10 aspheric surfaces. The focal length is 44.12 mm. It images an
object 60.0 mm in front of it with a magnification of -0.4. The numerical aperture on the side of
the object is 0.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.08.
- Field: image heights up to 20.13.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9187931.29 | 16.14 | 1.73077 / 40.51 |  |
| 2 | -171.745 | 1.5 | air |  |
| 3 | -577900.449 | 13.86 | 1.62041 / 60.29 |  |
| 4 | -142.408 | 55.61 | air |  |
| 5 | -30.718 | 1.5 | 1.5836 / 30.33 | asphere |
| 6 | 83.213 | 7.52 | air | asphere |
| 7 | 54.905 | 6.71 | 1.497 / 81.61 |  |
| 8 | -47.115 | 4.78 | air |  |
| 9 | 159.227 | 4.47 | 1.84666 / 23.78 |  |
| 10 | -46.111 | 1.5 | 1.72047 / 34.71 |  |
| 11 | 42.181 | 1.98 | air |  |
| 12 | infinity | -0.5 | air | stop |
| 13 | 31.466 | 6.97 | 1.53366 / 55.96 | asphere |
| 14 | -30.402 | 0.1 | air | asphere |
| 15 | -42.088 | 1.5 | 1.72047 / 34.71 |  |
| 16 | 35.055 | 5.79 | 1.618 / 63.33 |  |
| 17 | -162.06 | 0.1 | air |  |
| 18 | 79.437 | 6.27 | 1.497 / 81.61 | asphere |
| 19 | -56.262 | 0.47 | air | asphere |
| 20 | 26.495 | 5.93 | 1.72 / 43.69 |  |
| 21 | 71.583 | 1.19 | air |  |
| 22 | 79.04 | 1.67 | 1.58313 / 59.38 |  |
| 23 | 17.489 | 11.31 | air |  |
| 24 | -939.434 | 3.72 | 1.53366 / 55.96 | asphere |
| 25 | -78.289 | 10.98 | air | asphere |
| 26 | -17.724 | 5 | 1.53366 / 55.96 | asphere |
| 27 | -160.121 | 2.93 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 29 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 1.08837E-05 | -8.31696E-09 | 0 |
| 6 | 0 | 1.90152E-05 | 5.92495E-09 | 0 |
| 13 | 0 | -1.15501E-05 | -3.81941E-11 | 0 |
| 14 | -0.638 | 2.45955E-06 | -3.83848E-09 | 0 |
| 18 | -4.28 | 4.86399E-06 | 2.54101E-09 | 0 |
| 19 | 0 | -3.26843E-06 | 6.66087E-09 | 0 |
| 24 | 0 | -2.13531E-05 | 0 | 0 |
| 25 | 0 | -1.70921E-05 | 0 | 0 |
| 26 | -0.167 | 3.02664E-05 | -6.23547E-09 | 0 |
| 27 | 0 | -1.60019E-05 | -1.14301E-09 | -6.64954E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.12 | mm | 0.176 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.4 |  | 0.008 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
