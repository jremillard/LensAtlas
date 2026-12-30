# Imaging lens for near objects, 11 elements, 12.64 mm

- lens: US10162163B2/example-18
- source: US10162163B2
- example: Example 18, in text.md
- type: macro lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.64
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 11 elements with 10 aspheric surfaces. The focal length is 12.64 mm. It images an
object 30.1 mm in front of it with a magnification of -0.7. The numerical aperture on the side of
the object is 0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.1 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.18.
- Field: image heights up to 4.92.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.415 | 3.82 | 1.7552 / 27.51 |  |
| 2 | 2027.159 | 7.82 | air |  |
| 3 | 77.031 | 4.29 | 1.7552 / 27.51 |  |
| 4 | -284.348 | 2.68 | air |  |
| 5 | -20.023 | 1.45 | 1.6398 / 34.46 |  |
| 6 | 56.991 | 0.1 | air |  |
| 7 | 17.913 | 4.7 | 1.497 / 81.61 |  |
| 8 | -21.946 | 1.7 | air | asphere |
| 9 | 14.738 | 2.69 | 1.717 / 47.92 |  |
| 10 | -281.995 | 0.73 | 1.69895 / 30.13 |  |
| 11 | 36.28 | 0.82 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | -34.654 | 0.7 | 1.68893 / 31.07 |  |
| 14 | 10.551 | 0.1 | air | asphere |
| 15 | 9.913 | 4.39 | 1.497 / 81.54 | asphere |
| 16 | -23.929 | 0.1 | air | asphere |
| 17 | infinity | 15 | 1.84666 / 23.78 | plane plate |
| 18 | infinity | 0.13 | air |  |
| 19 | 13.672 | 3.04 | 1.76182 / 26.52 | asphere |
| 20 | -24.009 | 0.44 | air | asphere |
| 21 | -49.111 | 0.76 | 1.53368 / 55.90 | asphere |
| 22 | 10.855 | 3.72 | air | asphere |
| 23 | -7.526 | 0.71 | 1.53368 / 55.90 | asphere |
| 24 | 53.957 | 1.01 | air | asphere |
| 25 | infinity | 0.3 | 1.5164 / 65.06 | plane plate |
| 26 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -3.192 | 7.1392E-07 | 0 | 0 |
| 14 | 0 | 3.25419E-05 | 0 | 0 |
| 15 | -0.579 | 5.93467E-05 | 0 | 0 |
| 16 | 0 | 6.72038E-05 | 0 | 0 |
| 19 | 0 | 1.76259E-08 | -4.17456E-07 | 0 |
| 20 | 0 | 1.01402E-08 | 1.04686E-06 | 0 |
| 21 | 0 | 8.27455E-08 | 3.38041E-06 | 8.33125E-09 |
| 22 | 0 | 1.41816E-08 | -1.86899E-06 | 1.0651E-07 |
| 23 | 0 | -2.06017E-03 | 1.13032E-04 | -1.71376E-06 |
| 24 | 0 | -2.17095E-03 | 8.98014E-05 | -1.1536E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.64 | mm | 0.0506 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.7 |  | 0.014 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
