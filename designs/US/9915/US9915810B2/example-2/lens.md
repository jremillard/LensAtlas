# Projection zoom lens, 12 elements, 17.73 to 31.68 mm

- lens: US9915810B2/example-2
- source: US9915810B2
- example: Example 2, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.73 to 31.68
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Coretronic from the patent "Projection apparatus and projection lens with
three lens groups". It has 12 elements with 4 aspheric surfaces. The focal length is 17.73 to 31.68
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

| position | focal length | F-number | half field (deg) | d4 | d6 | d19 |
|---|---|---|---|---|---|---|
| 1 | 17.73 | not given | not given | 6.2 | 37.4 | 1 |
| 2 | 22.82 | not given | not given | 7.8 | 20.1 | 6.9 |
| 3 | 31.68 | not given | not given | 9.7 | 1 | 16.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.5 | 5.5 | 1.525 / 55.95 | asphere |
| 2 | 23.5 | 14.7 | air | asphere |
| 3 | -87.6 | 2.2 | 1.798 / 33.03 |  |
| 4 | 37.1 | d4 | air |  |
| 5 | 76 | 4.8 | 1.846 / 23.77 |  |
| 6 | -278.6 | d6 | air |  |
| 7 | 31.5 | 6.6 | 1.742 / 43.16 |  |
| 8 | infinity | 0.1 | air |  |
| 9 | 37.6 | 3.4 | 1.834 / 37.16 |  |
| 10 | 78.8 | 6.1 | air |  |
| 11 | -139.5 | 1.3 | 1.649 / 33.89 |  |
| 12 | 10.4 | 5.5 | 1.526 / 46.61 |  |
| 13 | 100.2 | 0.7 | air |  |
| 14 | infinity | 3.6 | 1.447 / 92.11 |  |
| 15 | -14.8 | 1 | 1.724 / 29.93 |  |
| 16 | infinity | 3.5 | air |  |
| 17 | infinity | 0.1 | air | stop |
| 18 | 169.2 | 4.2 | 1.523 / 47.31 | asphere |
| 19 | -18.3 | d19 | air | asphere |
| 20 | 122.6 | 2.4 | 1.819 / 37.93 |  |
| 21 | -42 | 0.1 | air |  |
| 22 | -38.8 | 1 | 1.803 / 36.32 |  |
| 23 | 279.2 | 29.3 | air |  |
| 24 | infinity | 1.1 | 1.509 / 60.97 | plane plate |
| 25 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.19E-05 | -1.22E-08 | 7.72E-12 | -3.27E-16 |
| 2 | 0 | 9.99E-06 | 6.57E-09 | -6.14E-11 | 6.06E-14 |
| 18 | 0 | -3.14E-05 | -7.82E-08 | -1.13E-11 | -2.43E-11 |
| 19 | 0 | -7.64E-06 | -1.04E-07 | 3.57E-10 | -2.48E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | paraxial distance of the image from surface 25, object at infinity | position 1 | 0.7 | mm | 0.45 | printed | Table four |
| image_distance_2 | paraxial distance of the image from surface 25, object at infinity | position 2 | 0.7 | mm | 0.45 | printed | Table four |
| image_distance_3 | paraxial distance of the image from surface 25, object at infinity | position 3 | 0.7 | mm | 0.45 | printed | Table four |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table five prints A6 of surface 1 as -1.22E+00, which is impossible. -1.22E-08 is used; the
  example of table one has -1.19E-08 there.
- The patent prints no focal length and no F-number. The focal lengths in this file are calculated
  from the table. The check is the image distance: at all three settings the display lies at the
  paraxial image, within the rounding of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
