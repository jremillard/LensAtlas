# Imaging lens for near objects, 12 elements, 69.72 mm

- lens: US10162163B2/example-13
- source: US10162163B2
- example: Example 13, in text.md
- type: macro lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 69.72
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 12 elements with 10 aspheric surfaces. The focal length is 69.72 mm. It images an
object 30.0 mm in front of it with a magnification of -0.16. The numerical aperture on the side of
the object is 0.03.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.03.
- Field: image heights up to 8.01.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.293 | 18.93 | 1.91082 / 35.25 |  |
| 2 | -279.22 | 0.5 | air |  |
| 3 | 60.002 | 20 | 1.91082 / 35.25 |  |
| 4 | 70.444 | 35.53 | air |  |
| 5 | 78.452 | 4.5 | 1.70154 / 41.24 |  |
| 6 | 10.629 | 10.47 | air |  |
| 7 | 46.386 | 3 | 1.53366 / 55.96 | asphere |
| 8 | -68.282 | 0.1 | air | asphere |
| 9 | 11.418 | 1.5 | 1.72047 / 34.71 |  |
| 10 | 8.425 | 3.57 | air |  |
| 11 | infinity | 1.08 | air | stop |
| 12 | -29.889 | 3.13 | 1.53366 / 55.96 | asphere |
| 13 | -13.747 | 0.4 | air | asphere |
| 14 | -16.912 | 1 | 1.72047 / 34.71 |  |
| 15 | 95.296 | 5.15 | 1.618 / 63.33 |  |
| 16 | -11.34 | 0.1 | air |  |
| 17 | 19.476 | 5.04 | 1.497 / 81.61 | asphere |
| 18 | -50.35 | 4.47 | air | asphere |
| 19 | 67.721 | 2.11 | 1.59551 / 39.24 |  |
| 20 | 19.044 | 3.03 | air |  |
| 21 | -51.602 | 2.82 | 1.53366 / 55.96 | asphere |
| 22 | -30 | 5.2 | air | asphere |
| 23 | 64.48 | 5 | 1.53366 / 55.96 | asphere |
| 24 | 42.674 | 3.07 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 26 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -2.00996E-05 | 0 | 0 |
| 8 | 0 | 1.73466E-05 | 0 | 0 |
| 12 | 0 | 9.05171E-12 | 2.95906E-08 | 0 |
| 13 | -2.626 | -1.95247E-05 | 7.51228E-07 | 0 |
| 17 | 0 | -4.30248E-05 | -5.77162E-08 | 0 |
| 18 | 0 | -1.0466E-04 | 1.38884E-07 | 0 |
| 21 | 0 | -1.97625E-04 | 0 | 0 |
| 22 | 0 | -1.56973E-04 | 6.09484E-07 | 0 |
| 23 | 0 | -2.57765E-04 | -8.40124E-07 | 0 |
| 24 | 0 | -1.35545E-04 | -1.83247E-06 | 1.06712E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 69.72 | mm | 0.279 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.16 |  | 0.006 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
