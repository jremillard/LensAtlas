# Zoom lens, 14 elements, 24.72 to 67.9 mm, f/4

- lens: US11106023B2/example-3
- source: US11106023B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.9
- f_number: 4
- half_field_deg: 43.9 to 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 14 elements and 4
aspheric surfaces. The focal length is 24.72 to 67.9 mm at f/4, with a half field of 43.9 to 16.6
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
| 1 | 24.72 | 4 | 43.9 | 1.704 | 24.986 | 4.613 | 8.064 | 12.846 | 0.1 |
| 2 | 46.31 | 4.28 | 24.1 | 15.094 | 8.476 | 8.792 | 3.886 | 26.958 | 0.099 |
| 3 | 67.9 | 4 | 16.6 | 33.353 | 2.89 | 10.677 | 2 | 33.303 | 0.098 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.74447 | 2.15 | 1.84666 / 23.8 | element 1 |
| 2 | 53.55851 | 8.02 | 1.72916 / 54.6 | element 2 |
| 3 | 478.39025 | d3 | air |  |
| 4 | 1000 | 2 | 1.7425 / 49.4 | element 3 |
| 5 | 17.13499 | 9.008 | air | asphere |
| 6 | -103.78967 | 1.5 | 1.755 / 52.3 | element 4 |
| 7 | 80.88445 | 0.942 | air |  |
| 8 | 41.82797 | 3.959 | 2.00069 / 25.5 | element 5 |
| 9 | 874.65992 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 25.63046 | 3.669 | 1.55332 / 71.7 | element 6, asphere |
| 12 | 649.10845 | 0.5 | air |  |
| 13 | 43.22955 | 1 | 1.83481 / 42.7 | element 7 |
| 14 | 18.28418 | 4.715 | 1.618 / 63.3 | element 8 |
| 15 | -90.2719 | 4.286 | air |  |
| 16 | -32.75074 | 1 | 1.816 / 46.6 | element 9 |
| 17 | 18.81533 | 5.331 | 1.59349 / 67 | element 10 |
| 18 | -22.38426 | d18 | air |  |
| 19 | -20.95545 | 1 | 1.8061 / 33.3 | element 11 |
| 20 | -38.43736 | 0.45 | air |  |
| 21 | 70.13258 | 6 | 1.62263 / 58.2 | element 12 |
| 22 | -25.2056 | d22 | air | asphere |
| 23 | -28.47777 | 3.307 | 1.6935 / 53.3 | element 13 |
| 24 | -21.27208 | 6.193 | air | asphere |
| 25 | -24.27627 | 1.5 | 1.61881 / 63.9 | element 14 |
| 26 | 106.34326 | d26 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 2.00686E-05 | 2.9781E-08 | 2.98043E-11 | 1.72509E-13 |
| 11 | 0 | -5.31955E-06 | 1.45892E-09 | 2.19477E-11 | -2.48946E-13 |
| 22 | 0 | 1.44228E-05 | -1.30721E-08 | 5.35466E-12 | -2.19209E-13 |
| 24 | 0 | 5.35295E-06 | 2.8995E-08 | -2.95842E-11 | 3.7528E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 14.546 | mm | 0.0582 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.9 deg, position 1 | 21.7 | mm | 0.434 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 46.31 | mm | 0.185 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 28.656 | mm | 0.115 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 35.001 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
