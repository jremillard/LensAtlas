# Imaging lens for near objects, 12 elements, 55.37 mm

- lens: US10162163B2/example-15
- source: US10162163B2
- example: Example 15, in text.md
- type: macro lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 55.37
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 12 elements with 11 aspheric surfaces. The focal length is 55.37 mm. It images an
object 30.0 mm in front of it with a magnification of -0.2. The numerical aperture on the side of
the object is 0.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.04.
- Field: image heights up to 9.95.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.107 | 17.36 | 1.91082 / 35.25 |  |
| 2 | -211.459 | 29.43 | air |  |
| 3 | 77.946 | 11.83 | 1.91082 / 35.25 |  |
| 4 | 164.873 | 21.87 | air |  |
| 5 | 52.979 | 4.27 | 1.53366 / 55.96 | asphere |
| 6 | 12.181 | 5.28 | air |  |
| 7 | -101.652 | 4.45 | 1.53366 / 55.96 | asphere |
| 8 | -48.773 | 2.58 | air | asphere |
| 9 | 18.213 | 1.5 | 1.7152 / 29.53 |  |
| 10 | 10.655 | 7.55 | air |  |
| 11 | infinity | -0.03 | air | stop |
| 12 | 44.133 | 3.17 | 1.53366 / 55.96 | asphere |
| 13 | -13.343 | 0.4 | air | asphere |
| 14 | -15.701 | 1.5 | 1.72066 / 34.42 |  |
| 15 | 95.296 | 3.31 | 1.618 / 63.33 |  |
| 16 | -17.999 | 2.9 | air |  |
| 17 | 24.221 | 4.38 | 1.497 / 81.61 | asphere |
| 18 | 259.803 | 4.14 | air | asphere |
| 19 | 16.111 | 3.02 | 1.59551 / 39.24 |  |
| 20 | 24.765 | 3.7 | air |  |
| 21 | -28.27 | 3.66 | 1.53366 / 55.96 | asphere |
| 22 | -30 | 5.42 | air | asphere |
| 23 | 27.481 | 5 | 1.53366 / 55.96 | asphere |
| 24 | 12.238 | 3 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 26 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.31309E-05 | 0 | 0 |
| 7 | 0 | 1.4805E-06 | 0 | 0 |
| 8 | 0 | 4.25733E-06 | 0 | 0 |
| 12 | 0 | -9.21321E-07 | 3.53938E-08 | 0 |
| 13 | -0.493 | -3.79073E-06 | -3.10354E-07 | 0 |
| 17 | 0 | 4.16918E-05 | -6.83531E-08 | 0 |
| 18 | 0 | 2.16273E-06 | -4.8936E-08 | 0 |
| 21 | 0 | 1.1481E-05 | 0 | 0 |
| 22 | 0 | 1.28351E-04 | 4.95827E-07 | 0 |
| 23 | 0 | -2.65185E-04 | 4.28039E-07 | 0 |
| 24 | 0 | -3.82953E-04 | 1.01724E-06 | -5.17604E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55.37 | mm | 0.221 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.2 |  | 0.006 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
