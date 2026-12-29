# Projection lens for a television tube, 74.91 mm, F/0.98

- lens: US5329363A/table-4
- source: US5329363A
- example: Table 4, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 74.9064
- f_number: 0.9844
- half_field_deg: 39.9
- magnification: -0.1073
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "Projection lens systems
having reduced spherochromatism". It throws the picture of a bright one-color tube on a large
screen. A weak front lens with aspheres corrects the errors of the wide beam, the lenses in the
middle do the work, and a strong negative lens stands at the tube. The first lens is of styrene,
which spreads the colors more than acrylic, and this keeps the sharpness equal for red and blue. The
table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 765.4657 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.6434 | 8 | 1.59495 / 30.7 | asphere |
| 2 | 111.9535 | 12.30686 | air | asphere |
| 3 | -94.8971 | 8 | 1.49354 / 57.3 | asphere |
| 4 | -100.3526 | 1 | air | asphere |
| 5 | 75.6 | 19 | 1.64129 / 55.2 |  |
| 6 | -550 | 1 | air |  |
| 7 | 268.7314 | 13 | 1.49354 / 57.3 | asphere |
| 8 | -892.9786 | 10.81457 | air | asphere |
| 9 | -3442.9641 | 8 | 1.53111 / 46.5 | asphere |
| 10 | -115.4714 | 25.803 | air | asphere |
| 11 | -44.7422 | 4 | 1.53111 / 46.5 | asphere |
| 12 | -42.7 | 9 | 1.43300 / 50.0 | cooling liquid |
| 13 | infinity | 14.6 | 1.56600 / 50.0 | glass of the tube |
| 14 | -350 | -0.00025 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.5997E-07 | -5.501E-10 | 4.5017E-14 | 1.6289E-17 | 3.2925E-21 | 4.4717E-24 |
| 2 | 0 | -3.5703E-07 | -5.5422E-12 | -6.4788E-13 | 1.1737E-15 | -6.5545E-19 | 1.3011E-22 |
| 3 | 0 | 1.1949E-06 | 8.2429E-10 | -8.8718E-14 | 1.4705E-17 | -1.5112E-20 | -3.652E-23 |
| 4 | 0 | 1.8222E-06 | 2.6373E-10 | 4.1227E-13 | -3.0488E-16 | -4.8246E-20 | 2.1686E-23 |
| 7 | 0 | 1.7833E-06 | 6.8168E-10 | -2.5311E-13 | 2.813E-17 | 1.0473E-19 | -2.5513E-23 |
| 8 | 0 | 5.2401E-07 | 3.4767E-10 | 1.9931E-13 | -1.4249E-16 | 2.0854E-20 | 1.4086E-23 |
| 9 | 0 | -1.2382E-06 | -4.2678E-09 | 1.0285E-11 | -1.5206E-14 | 1.0972E-17 | -2.7159E-21 |
| 10 | 0 | -1.065E-06 | 1.8082E-09 | -5.7506E-12 | 8.9174E-15 | -6.8123E-18 | 2.4529E-21 |
| 11 | 0 | -6.5454E-06 | 1.4728E-08 | -2.7786E-11 | 2.7865E-14 | -1.3998E-17 | 2.531E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 74.9064 | mm | 0.1498128 | printed | Table 4 |
| magnification | magnification |  | -0.1073 |  | 0.000429 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number: the patent prints the working F-number for the close screen, 1.09. Here it is divided by
  1 + magnification, which gives the F-number for a far object.
- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
