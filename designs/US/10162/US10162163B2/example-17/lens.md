# Imaging lens for near objects, 11 elements, 11.77 mm

- lens: US10162163B2/example-17
- source: US10162163B2
- example: Example 17, in text.md
- type: macro lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.77
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 11 elements with 10 aspheric surfaces. The focal length is 11.77 mm. It images an
object 21.9 mm in front of it with a magnification of -0.7. The numerical aperture on the side of
the object is 0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.9 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.18.
- Field: image heights up to 4.92.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.496 | 5 | 1.7552 / 27.51 |  |
| 2 | -48.147 | 0.11 | air |  |
| 3 | -411.922 | 2.98 | 1.7552 / 27.51 |  |
| 4 | -53.42 | 9.2 | air |  |
| 5 | -15.584 | 6.21 | 1.6398 / 34.46 |  |
| 6 | 88.788 | 0.29 | air |  |
| 7 | 17.754 | 3.67 | 1.497 / 81.61 |  |
| 8 | -20.595 | 0.57 | air | asphere |
| 9 | 15.281 | 2.4 | 1.717 / 47.92 |  |
| 10 | -922.547 | 0.7 | 1.69895 / 30.13 |  |
| 11 | 41.748 | 0.77 | air |  |
| 12 | infinity | 0.68 | air | stop |
| 13 | -49.176 | 0.7 | 1.68893 / 31.07 |  |
| 14 | 10.388 | 0.12 | air | asphere |
| 15 | 10.13 | 3.32 | 1.497 / 81.54 | asphere |
| 16 | -23.138 | 0.1 | air | asphere |
| 17 | infinity | 14.46 | 1.84666 / 23.78 | plane plate |
| 18 | infinity | 0.11 | air |  |
| 19 | 14.073 | 3.02 | 1.76182 / 26.52 | asphere |
| 20 | -25.604 | 0.82 | air | asphere |
| 21 | -301.832 | 0.76 | 1.53368 / 55.90 | asphere |
| 22 | 10.732 | 4 | air | asphere |
| 23 | -6.048 | 0.7 | 1.53368 / 55.90 | asphere |
| 24 | 280.562 | 1 | air | asphere |
| 25 | infinity | 0.3 | 1.5164 / 65.06 | plane plate |
| 26 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -2.427 | 6.55778E-06 | 0 | 0 |
| 14 | 0 | 7.74428E-05 | 0 | 0 |
| 15 | -0.579 | 1.1421E-04 | 0 | 0 |
| 16 | 0 | 8.06412E-05 | 0 | 0 |
| 19 | 0 | -2.70276E-06 | -2.05877E-06 | 0 |
| 20 | 0 | 2.62769E-06 | 3.82714E-07 | 0 |
| 21 | 0 | -2.3765E-07 | 7.47463E-06 | 1.06625E-07 |
| 22 | 0 | 2.84086E-07 | -6.58956E-06 | 2.26599E-07 |
| 23 | 0 | -1.11575E-03 | 4.22639E-05 | 6.32025E-07 |
| 24 | 0 | -1.75257E-03 | 4.53363E-05 | 4.97358E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.77 | mm | 0.0471 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.7 |  | 0.014 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
