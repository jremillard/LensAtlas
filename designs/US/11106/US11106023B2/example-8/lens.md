# Zoom lens, 14 elements, 24.72 to 67.89 mm, f/4

- lens: US11106023B2/example-8
- source: US11106023B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.89
- f_number: 4
- half_field_deg: 44.9 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 14 elements and 5
aspheric surfaces. The focal length is 24.72 to 67.89 mm at f/4, with a half field of 44.9 to 16.5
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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d22 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4 | 44.9 | 2 | 20.989 | 4.914 | 5.044 | 12.462 | 0.1 |
| 2 | 46.31 | 4 | 23.8 | 19.945 | 5.771 | 2.181 | 4.055 | 26.394 | 0.1 |
| 3 | 67.89 | 4 | 16.5 | 36.744 | 1 | 2.103 | 1 | 37.651 | 0.101 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.51174 | 2.15 | 1.84666 / 23.8 | element 1 |
| 2 | 68.14169 | 8.5 | 1.755 / 52.3 | element 2 |
| 3 | -1607.2165 | d3 | air |  |
| 4 | 643.64333 | 2 | 1.85135 / 40.1 | element 3 |
| 5 | 22.47852 | 12.291 | air | asphere |
| 6 | -49.00635 | 1.5 | 1.49782 / 82.6 | element 4 |
| 7 | 35.41428 | 0.1 | air |  |
| 8 | 32.93414 | 4 | 2.00069 / 25.5 | element 5 |
| 9 | 134.12564 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 23.68026 | 5 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -51.23473 | 1.136 | air |  |
| 13 | 87.42815 | 1 | 1.97484 / 25.9 | element 7 |
| 14 | 48.006 | 5 | 1.618 / 63.3 | element 8 |
| 15 | -93.41134 | 1.653 | air |  |
| 16 | -27.67767 | 4.5 | 1.618 / 63.3 | element 9 |
| 17 | -14.25207 | 1 | 1.63137 / 35.1 | element 10 |
| 18 | 3549.6296 | d18 | air |  |
| 19 | 34.01132 | 1.5 | 1.83858 / 33.3 | element 11 |
| 20 | 52.01107 | 6.5 | air |  |
| 21 | 505.5544 | 4 | 1.59201 / 67 | element 12, asphere |
| 22 | -61.72425 | d22 | air | asphere |
| 23 | 106.95458 | 10 | 1.5168 / 64.1 | element 13 |
| 24 | -20 | 1.5 | 1.7433 / 49.3 | element 14 |
| 25 | 144.5068 | d25 | air | asphere |
| 26 | infinity | 1.5 | 1.5168 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 1.29856E-05 | 3.72807E-08 | -9.91643E-11 | 5.62653E-13 |
| 11 | 0 | -6.13337E-06 | 1.52342E-08 | -1.33494E-10 | 5.0728E-13 |
| 21 | 0 | -1.56957E-05 | -4.44053E-08 | -8.01823E-10 | -6.52474E-14 |
| 22 | 0 | 6.23173E-06 | -4.75716E-08 | -5.19265E-10 | -1.02402E-13 |
| 25 | 0 | 1.2549E-06 | 3.0076E-08 | -1.22687E-10 | 3.40306E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 14.062 | mm | 0.0562 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.9 deg, position 1 | 21.7 | mm | 0.434 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 46.31 | mm | 0.185 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 27.994 | mm | 0.112 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 67.89 | mm | 0.272 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 39.252 | mm | 0.157 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
