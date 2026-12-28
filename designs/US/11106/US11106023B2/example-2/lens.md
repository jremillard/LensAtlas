# Zoom lens, 14 elements, 24.72 to 67.9 mm, f/4

- lens: US11106023B2/example-2
- source: US11106023B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.9
- f_number: 4
- half_field_deg: 43.6 to 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 14 elements and 4
aspheric surfaces. The focal length is 24.72 to 67.9 mm at f/4, with a half field of 43.6 to 16.8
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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4 | 43.6 | 1.607 | 23.402 | 4.665 | 8.519 | 13.385 | 0.1 |
| 2 | 46.31 | 4 | 24.3 | 15.176 | 8.272 | 9.193 | 3.992 | 27.544 | 0.099 |
| 3 | 67.9 | 4 | 16.8 | 31.798 | 2.87 | 11.184 | 2 | 33.962 | 0.099 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.32483 | 2.15 | 1.84666 / 23.8 | element 1 |
| 2 | 47.40907 | 8.4 | 1.755 / 52.3 | element 2 |
| 3 | 322.63295 | d3 | air |  |
| 4 | 400 | 1.8 | 1.74353 / 49.5 | element 3 |
| 5 | 16.36859 | 9.475 | air | asphere |
| 6 | -167.05753 | 2.029 | 1.755 / 52.3 | element 4 |
| 7 | 52.89355 | 0.797 | air |  |
| 8 | 36.08835 | 4.01 | 2.00069 / 25.5 | element 5 |
| 9 | 256.44936 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 25.91417 | 3.857 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -275.22572 | 1.078 | air |  |
| 13 | 51.71743 | 1 | 1.83481 / 42.7 | element 7 |
| 14 | 21.38295 | 4.402 | 1.618 / 63.3 | element 8 |
| 15 | -80.10599 | 3.539 | air |  |
| 16 | -29.70942 | 1 | 1.816 / 46.6 | element 9 |
| 17 | 18.35723 | 5.582 | 1.59349 / 67 | element 10 |
| 18 | -21.31475 | d18 | air |  |
| 19 | -21.9883 | 1 | 1.7495 / 35.2 | element 11 |
| 20 | -53.12352 | 0.1 | air |  |
| 21 | 62.90338 | 5.816 | 1.62263 / 58.2 | element 12 |
| 22 | -25.22856 | d22 | air | asphere |
| 23 | -35.90246 | 3.521 | 1.62263 / 58.2 | element 13 |
| 24 | -23 | 6.177 | air | asphere |
| 25 | -23.30716 | 1.5 | 1.618 / 63.3 | element 14 |
| 26 | 150.39447 | d26 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 2.31089E-05 | 3.91931E-08 | 8.80919E-12 | 3.83889E-13 |
| 11 | 0 | -6.11034E-06 | 4.6553E-09 | -7.97458E-11 | 3.48297E-13 |
| 22 | 0 | 1.49147E-05 | -1.52664E-08 | -4.38703E-11 | -3.36461E-14 |
| 24 | 0 | 3.38657E-06 | 2.7877E-08 | 3.43065E-11 | 1.67177E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 15.085 | mm | 0.0603 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.6 deg, position 1 | 21.7 | mm | 0.434 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 46.31 | mm | 0.185 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 29.244 | mm | 0.117 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 35.661 | mm | 0.143 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
