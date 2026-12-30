# Imaging lens for near objects, 11 elements, 12.21 mm

- lens: US10162163B2/example-19
- source: US10162163B2
- example: Example 19, in text.md
- type: macro lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.21
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 11 elements with 10 aspheric surfaces. The focal length is 12.21 mm. It images an
object 30.1 mm in front of it with a magnification of -0.8. The numerical aperture on the side of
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
| 1 | 26.174 | 2.53 | 1.7552 / 27.51 |  |
| 2 | 181.093 | 4.69 | air |  |
| 3 | 80 | 2.74 | 1.7552 / 27.51 |  |
| 4 | -222.051 | 5.36 | air |  |
| 5 | -19.728 | 1.01 | 1.6398 / 34.46 |  |
| 6 | 55.506 | 0.1 | air |  |
| 7 | 18.713 | 4.22 | 1.497 / 81.61 |  |
| 8 | -20.481 | 1.82 | air | asphere |
| 9 | 14.895 | 2.67 | 1.717 / 47.92 |  |
| 10 | -170.914 | 0.71 | 1.69895 / 30.13 |  |
| 11 | 37.736 | 0.8 | air |  |
| 12 | infinity | 0.78 | air | stop |
| 13 | -32.704 | 0.7 | 1.68893 / 31.07 |  |
| 14 | 10.611 | 0.1 | air | asphere |
| 15 | 9.944 | 7.91 | 1.497 / 81.54 | asphere |
| 16 | -23.726 | 0.3 | air | asphere |
| 17 | infinity | 15 | 1.84666 / 23.78 | plane plate |
| 18 | infinity | 0.34 | air |  |
| 19 | 14.537 | 3.07 | 1.76182 / 26.52 | asphere |
| 20 | -22.336 | 0.43 | air | asphere |
| 21 | -39.9 | 0.76 | 1.53368 / 55.90 | asphere |
| 22 | 10.795 | 3.75 | air | asphere |
| 23 | -8.659 | 0.86 | 1.53368 / 55.90 | asphere |
| 24 | 34.534 | 1.04 | air | asphere |
| 25 | infinity | 0.3 | 1.5164 / 65.06 | plane plate |
| 26 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -2.501 | 3.96328E-07 | 0 | 0 |
| 14 | 0 | 7.37862E-05 | 0 | 0 |
| 15 | -0.579 | 9.90599E-05 | 0 | 0 |
| 16 | 0 | 6.45169E-05 | 0 | 0 |
| 19 | 0 | -1.65312E-07 | -3.31238E-08 | 0 |
| 20 | 0 | 6.33148E-08 | 1.47372E-06 | 0 |
| 21 | 0 | 2.52692E-08 | 1.69426E-06 | 2.53564E-08 |
| 22 | 0 | 9.53833E-09 | -7.46227E-07 | 1.01372E-07 |
| 23 | 0 | -1.69115E-03 | 9.17126E-05 | -1.39048E-06 |
| 24 | 0 | -1.71866E-03 | 6.91391E-05 | -8.66396E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.21 | mm | 0.0488 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.8 |  | 0.016 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
