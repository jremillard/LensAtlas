# Zoom lens, 12 elements, 24.72 to 67.9 mm, f/4

- lens: US11231566B2/example-4
- source: US11231566B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.9
- f_number: 4
- half_field_deg: 44.8 to 16.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 12 elements and 6
aspheric surfaces. The focal length is 24.72 to 67.9 mm at f/4, with a half field of 44.8 to 16.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4 | 44.8 | 2 | 24.453 | 3.531 | 30.484 | 0.101 |
| 2 | 46.32 | 4 | 24.2 | 18.027 | 5.483 | 1.737 | 46.169 | 0.102 |
| 3 | 67.9 | 4 | 16.7 | 34.324 | 0.1 | 0.1 | 56.802 | 0.102 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.62477 | 2.15 | 1.84666 / 23.8 | element 1 |
| 2 | 57.73166 | 8.6 | 1.755 / 52.3 | element 2 |
| 3 | 1380.4794 | d3 | air |  |
| 4 | -252.60716 | 2 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 19.73259 | 11.312 | air | asphere |
| 6 | -40.46779 | 1.5 | 1.49782 / 82.6 | element 4 |
| 7 | 146.36804 | 0.1 | air |  |
| 8 | 64.01884 | 4.055 | 2.001 / 29.1 | element 5 |
| 9 | -126.68848 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 30.22445 | 3 | 1.59201 / 67 | element 6, asphere |
| 12 | 51.2763 | 5.037 | air |  |
| 13 | 57.69494 | 3 | 1.85896 / 22.7 | element 7 |
| 14 | -45.14666 | 0.1 | air |  |
| 15 | 106.93037 | 4.3 | 1.49782 / 82.6 | element 8 |
| 16 | -30.19382 | 1.5 | 1.85896 / 22.7 | element 9 |
| 17 | 23.72608 | 2.966 | air |  |
| 18 | 23.40247 | 6 | 1.4971 / 81.5 | element 10, asphere |
| 19 | -18.45086 | d19 | air | asphere |
| 20 | 757.78393 | 2.8 | 1.92119 / 24 | element 11 |
| 21 | -62.34786 | 0.172 | air |  |
| 22 | -73.09604 | 1.5 | 1.80139 / 45.5 | element 12 |
| 23 | 26.98448 | d23 | air | asphere |
| 24 | infinity | 1.5 | 1.5168 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 9.70747E-06 | -3.5277E-08 | 6.58152E-11 | -4.95165E-14 |
| 5 | -1 | 2.00742E-05 | 3.39646E-08 | -2.35998E-10 | 6.14412E-13 |
| 11 | 0 | -1.87683E-05 | -3.17314E-08 | -8.74929E-11 | 1.27393E-13 |
| 18 | 0 | -2.29499E-05 | -5.63341E-08 | 5.89446E-10 | -2.45654E-12 |
| 19 | 0 | 2.51719E-05 | -1.53372E-07 | 1.18933E-09 | -4.11191E-12 |
| 23 | 0 | -2.18656E-06 | 7.65289E-08 | -5.83461E-10 | 2.30823E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 32.085 | mm | 0.128 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.8 deg, position 1 | 21.7 | mm | 0.434 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 46.32 | mm | 0.185 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 47.771 | mm | 0.191 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 58.404 | mm | 0.234 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
