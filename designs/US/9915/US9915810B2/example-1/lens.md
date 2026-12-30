# Projection zoom lens, 12 elements, 17.76 to 31.81 mm

- lens: US9915810B2/example-1
- source: US9915810B2
- example: Example 1, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.76 to 31.81
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Coretronic from the patent "Projection apparatus and projection lens with
three lens groups". It has 12 elements with 4 aspheric surfaces. The focal length is 17.76 to 31.81
mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d19 |
|---|---|---|---|---|---|
| 1 | 17.76 | not given | not given | 35.1 | 1 |
| 2 | 22.89 | not given | not given | 17.8 | 6.9 |
| 3 | 31.81 | not given | not given | 1 | 17.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.5 | 5.5 | 1.52 / 55.95 | asphere |
| 2 | 23.6 | 14.8 | air | asphere |
| 3 | -77.6 | 2.2 | 1.78 / 27.88 |  |
| 4 | 35.7 | 8.4 | air |  |
| 5 | 63.3 | 5.6 | 1.84 / 23.78 |  |
| 6 | -242.3 | d6 | air |  |
| 7 | 31.6 | 6.1 | 1.73 / 43.8 |  |
| 8 | infinity | 0.1 | air |  |
| 9 | 37.6 | 3.2 | 1.82 / 37.43 |  |
| 10 | 70.8 | 5.5 | air |  |
| 11 | -171.5 | 1.3 | 1.64 / 33.9 |  |
| 12 | 10.6 | 5.7 | 1.53 / 45.4 |  |
| 13 | 90.3 | 0.18 | air |  |
| 14 | infinity | 4.7 | 1.45 / 84.5 |  |
| 15 | -14.8 | 1.6 | 1.72 / 33.05 |  |
| 16 | infinity | 2.7 | air |  |
| 17 | infinity | 0.1 | air | stop |
| 18 | 191.8 | 4.4 | 1.53 / 44.75 | asphere |
| 19 | -18.1 | d19 | air | asphere |
| 20 | 249.5 | 2.2 | 1.81 / 38.41 |  |
| 21 | -49.4 | 0.1 | air |  |
| 22 | -45.5 | 1 | 1.81 / 25.24 |  |
| 23 | infinity | 29.3 | air |  |
| 24 | infinity | 1.1 | 1.509 / 60.97 | plane plate |
| 25 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.28E-05 | -1.19E-08 | 6.45E-12 | 2.38E-16 |
| 2 | 0 | 1.1E-05 | 1.24E-08 | -6.31E-11 | 5.57E-14 |
| 18 | 0 | -3.32E-05 | -9.41E-08 | 2.76E-11 | -2.69E-11 |
| 19 | 0 | -6.92E-06 | -1.25E-07 | 5.57E-10 | -2.66E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | paraxial distance of the image from surface 25, object at infinity | position 1 | 0.7 | mm | 0.45 | printed | Table one |
| image_distance_2 | paraxial distance of the image from surface 25, object at infinity | position 2 | 0.7 | mm | 0.45 | printed | Table one |
| image_distance_3 | paraxial distance of the image from surface 25, object at infinity | position 3 | 0.7 | mm | 0.45 | printed | Table one |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. The focal lengths in this file are calculated
  from the table. The check is the image distance: at all three settings the display lies at the
  paraxial image, within the rounding of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
