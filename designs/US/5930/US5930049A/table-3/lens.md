# Lithography lens for 365 nm, NA 0.615, embodiment 2

- lens: US5930049A/table-3
- source: US5930049A
- example: Table 3, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.615
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for wafer steppers with the light of the i-line of a mercury lamp (365 nm), by
Nikon, from the patent "Projection optical system and method of using such system for manufacturing
devices". Telecentric on both sides.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 89.961695 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.123.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 750.16279 | 31.5 | 1.615481 |  |
| 2 | -220 | 1 | air |  |
| 3 | -218.06788 | 15 | 1.612652 |  |
| 4 | 325.9757 | 5.5 | air |  |
| 5 | 491.19195 | 29 | 1.488581 |  |
| 6 | -347.17405 | 0.5 | air |  |
| 7 | 209.56408 | 29 | 1.615481 |  |
| 8 | -2963.85079 | 0.1 | air |  |
| 9 | 240.78134 | 32.64374 | 1.612652 |  |
| 10 | 117.46219 | 14.5 | air |  |
| 11 | 244.32765 | 34.45279 | 1.615481 |  |
| 12 | -460.28921 | 0.5 | air |  |
| 13 | infinity | 14 | 1.488581 |  |
| 14 | 111.22015 | 22.5 | air |  |
| 15 | -345.82103 | 11 | 1.488581 |  |
| 16 | 166.18604 | 40.292246 | air |  |
| 17 | -139.6088 | 19.485492 | 1.615481 |  |
| 18 | infinity | 11.087291 | air |  |
| 19 | -687.60891 | 50.004491 | 1.615481 |  |
| 20 | -179.90164 | 13.955924 | air |  |
| 21 | -133.90676 | 30.456495 | 1.615481 |  |
| 22 | -169.00248 | 0.21135 | air |  |
| 23 | -768.89404 | 24.230173 | 1.615481 |  |
| 24 | -367.90453 | 0.697066 | air |  |
| 25 | 589.13165 | 28 | 1.615481 |  |
| 26 | -665.24739 | 1 | air |  |
| 27 | 294.16305 | 27.5 | 1.615481 |  |
| 28 | -8769.55173 | 5 | air |  |
| 29 | 253.91512 | 62.624436 | 1.615481 |  |
| 30 | 263.05747 | 5.5 | air |  |
| 31 | 376.43451 | 16 | 1.612652 |  |
| 32 | 127.23648 | 31.365482 | air |  |
| 33 | -239.44157 | 18.177545 | 1.615481 |  |
| 34 | 377.83226 | 25.803559 | air |  |
| 35 | -128.22564 | 24.700973 | 1.612652 |  |
| 36 | -4833.52939 | 1.375434 | air |  |
| 37 | -4745.08654 | 38 | 1.488581 |  |
| 38 | -185.32072 | 4.501154 | air |  |
| 39 | infinity | 10 | air | stop |
| 40 | -1309.89752 | 22.5 | 1.488581 |  |
| 41 | -258.91713 | 0.5 | air |  |
| 42 | 494.92084 | 36.2 | 1.615481 |  |
| 43 | -358.82852 | 7 | air |  |
| 44 | -257.60152 | 22.5 | 1.612652 |  |
| 45 | -419.07467 | 0.5 | air |  |
| 46 | 505.02516 | 22.5 | 1.612652 |  |
| 47 | 272.40529 | 4.5 | air |  |
| 48 | 317.61979 | 35 | 1.488581 |  |
| 49 | -792.8984 | 0.5 | air |  |
| 50 | 218.71786 | 28.962888 | 1.488581 |  |
| 51 | 662.60545 | 0.5 | air |  |
| 52 | 161.06828 | 28.860652 | 1.488581 |  |
| 53 | 349.22176 | 0.5 | air |  |
| 54 | 140.5253 | 40.5 | 1.488581 |  |
| 55 | 1115.07674 | 1.2 | air |  |
| 56 | 1121.39823 | 27.157998 | 1.612652 |  |
| 57 | 78.14303 | 25.119961 | air |  |
| 58 | 83.95729 | 61.871165 | 1.615481 |  |
| 59 | 610.60171 | 18.5 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints 15.6 mm for the radius of the exposure area on the wafer.
- Aperture: the patent gives the numerical aperture at the image, 0.615. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints 80.999999 for the distance of the object. The printed total length of
  1206 needs 89.961695, and only with it the printed magnification and image distance follow. It is
  used.
- With this correction the path difference on the axis at NA 0.615 is 0.037 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
