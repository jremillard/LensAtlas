# Imaging lens for near objects, 14 elements, 36.39 mm

- lens: US10162163B2/example-10
- source: US10162163B2
- example: Example 10, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 36.39
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 10 aspheric surfaces. The focal length is 36.39 mm. It images an
object 22.0 mm in front of it with a magnification of -0.4. The numerical aperture on the side of
the object is 0.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 22 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.08.
- Field: image heights up to 10.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 12.02 | 1.744 / 44.78 |  |
| 2 | -75.5 | 15.36 | air |  |
| 3 | 150 | 6.54 | 1.744 / 44.78 |  |
| 4 | -120.513 | 13.67 | air |  |
| 5 | 29.997 | 3.4 | 1.65844 / 50.88 |  |
| 6 | 21.508 | 7.64 | air |  |
| 7 | -16.766 | 1.51 | 1.68893 / 31.08 | asphere |
| 8 | 23.675 | 4.33 | air | asphere |
| 9 | 78.561 | 4.88 | 1.497 / 81.61 |  |
| 10 | -17.774 | 0.31 | air |  |
| 11 | 144.084 | 4.14 | 1.84666 / 23.78 |  |
| 12 | -20.335 | 2.18 | 1.72047 / 34.71 |  |
| 13 | 48.592 | 1.09 | air |  |
| 14 | infinity | -0.54 | air | stop |
| 15 | 22.36 | 4.08 | 1.53366 / 55.96 | asphere |
| 16 | -51.095 | 0.3 | air | asphere |
| 17 | -91.654 | 1.5 | 1.72047 / 34.71 |  |
| 18 | 16.117 | 5.91 | 1.618 / 63.33 |  |
| 19 | -27.784 | 0.1 | air |  |
| 20 | infinity | 21 | 1.84666 / 23.78 | plane plate |
| 21 | infinity | 0.1 | air |  |
| 22 | 22.867 | 5.99 | 1.497 / 81.61 | asphere |
| 23 | -29.539 | 0.3 | air | asphere |
| 24 | 39.218 | 2.45 | 1.70154 / 41.24 |  |
| 25 | 12.794 | 5.51 | air |  |
| 26 | -100.547 | 4.5 | 1.53366 / 55.96 | asphere |
| 27 | -15 | 1.73 | air | asphere |
| 28 | -13.523 | 1 | 1.53366 / 55.96 | asphere |
| 29 | 34.257 | 3 | air | asphere |
| 30 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1 | -3.70912E-05 | 1.59394E-07 |
| 8 | -0.553 | -2.1794E-06 | 0 |
| 15 | 0 | 1.98953E-06 | 0 |
| 16 | 6.562 | 4.04195E-05 | 0 |
| 22 | 0 | 8.15542E-06 | 0 |
| 23 | 0 | 5.13863E-05 | 0 |
| 26 | 0 | -1.94239E-04 | 0 |
| 27 | 0 | -1.89042E-05 | 0 |
| 28 | 0 | 8.97798E-05 | 0 |
| 29 | 0 | -2.09862E-04 | 1.99502E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.39 | mm | 0.146 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.4 |  | 0.008 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
