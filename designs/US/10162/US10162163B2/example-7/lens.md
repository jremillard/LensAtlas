# Imaging lens for near objects, 14 elements, 46.48 mm

- lens: US10162163B2/example-7
- source: US10162163B2
- example: Example 7, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 46.48
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 10 aspheric surfaces. The focal length is 46.48 mm. It images an
object 76.0 mm in front of it with a magnification of -0.4. The numerical aperture on the side of
the object is 0.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 76 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.05.
- Field: image heights up to 20.12.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 809.519 | 15.5 | 1.73077 / 40.51 |  |
| 2 | -211.448 | 1.75 | air |  |
| 3 | -182259.026 | 12.52 | 1.62041 / 60.29 |  |
| 4 | -155.307 | 53.42 | air |  |
| 5 | -35.463 | 1.53 | 1.5836 / 30.33 | asphere |
| 6 | 99.984 | 5.96 | air | asphere |
| 7 | 63.281 | 5.91 | 1.497 / 81.61 |  |
| 8 | -55.037 | 15.25 | air |  |
| 9 | 87.469 | 3.37 | 1.84666 / 23.78 |  |
| 10 | -70.15 | 1.65 | 1.72047 / 34.71 |  |
| 11 | 33.296 | 1.39 | air |  |
| 12 | infinity | 0.25 | air | stop |
| 13 | 27.96 | 4.57 | 1.53366 / 55.96 | asphere |
| 14 | -33.555 | 0.1 | air | asphere |
| 15 | -66.002 | 2.53 | 1.72047 / 34.71 |  |
| 16 | 25.355 | 4.02 | 1.618 / 63.33 |  |
| 17 | 216 | 0.1 | air |  |
| 18 | 96.15 | 4.11 | 1.497 / 81.61 | asphere |
| 19 | -59.233 | 1.94 | air | asphere |
| 20 | 23.183 | 5.11 | 1.72 / 43.69 |  |
| 21 | 125.863 | 1.18 | air |  |
| 22 | 85.26 | 1.64 | 1.58313 / 59.38 |  |
| 23 | 15.736 | 11.63 | air |  |
| 24 | -196.157 | 3.95 | 1.53366 / 55.96 | asphere |
| 25 | -71.846 | 11.15 | air | asphere |
| 26 | -19.319 | 5 | 1.53366 / 55.96 | asphere |
| 27 | -248.081 | 3.45 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 29 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 8.13136E-06 | -5.31392E-09 | 0 |
| 6 | 0 | 1.4426E-05 | 2.49441E-10 | 0 |
| 13 | 0 | -1.27107E-05 | -7.33241E-09 | 0 |
| 14 | -0.873 | 3.56248E-06 | -1.73093E-09 | 0 |
| 18 | -12.398 | 2.8762E-06 | 8.91012E-09 | 0 |
| 19 | 0 | -9.51161E-06 | 2.46205E-10 | 0 |
| 24 | 0 | -5.8315E-06 | 0 | 0 |
| 25 | 0 | 2.5984E-06 | 0 | 0 |
| 26 | 0.108 | 3.78586E-05 | -1.58747E-08 | 0 |
| 27 | 0 | -1.66449E-05 | 1.44247E-08 | -1.2986E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.48 | mm | 0.186 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.4 |  | 0.008 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
