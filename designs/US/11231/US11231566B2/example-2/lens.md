# Zoom lens, 12 elements, 24.72 to 67.9 mm, f/4

- lens: US11231566B2/example-2
- source: US11231566B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.9
- f_number: 4
- half_field_deg: 43.4 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 12 elements and 6
aspheric surfaces. The focal length is 24.72 to 67.9 mm at f/4, with a half field of 43.4 to 16.5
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

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4 | 43.4 | 2 | 22.008 | 3.665 | 11.952 | 0.101 |
| 2 | 46.31 | 4 | 23.6 | 18.199 | 6.706 | 3.116 | 25.405 | 0.102 |
| 3 | 67.9 | 4 | 16.5 | 30.446 | 1.701 | 1.77 | 36.955 | 0.102 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.37239 | 2.191 | 1.84666 / 23.8 | element 1 |
| 2 | 51.98777 | 8.571 | 1.755 / 52.3 | element 2 |
| 3 | 2070.6765 | d3 | air |  |
| 4 | 641.99827 | 2 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 16.81311 | 8.912 | air | asphere |
| 6 | -42.25332 | 1.5 | 1.49782 / 82.6 | element 4 |
| 7 | 110.99976 | 0.132 | air |  |
| 8 | 41.80583 | 3.451 | 2.00069 / 25.5 | element 5 |
| 9 | 1058.3395 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 39.00831 | 2.77 | 1.4971 / 81.5 | element 6, asphere |
| 12 | 140.27569 | 0.1 | air |  |
| 13 | 43.60704 | 3 | 1.85896 / 22.7 | element 7 |
| 14 | 289.56516 | 0.1 | air |  |
| 15 | 18.654 | 3.904 | 1.49782 / 82.6 | element 8 |
| 16 | 75.27582 | 1.5 | 1.85896 / 22.7 | element 9 |
| 17 | 16.9154 | 7.449 | air |  |
| 18 | 23.17679 | 5.123 | 1.4971 / 81.5 | element 10, asphere |
| 19 | -24.33043 | d19 | air | asphere |
| 20 | 99.02941 | 1.5 | 1.7433 / 49.3 | element 11, asphere |
| 21 | 22.73753 | d21 | air |  |
| 22 | -272.2891 | 4.264 | 1.48749 / 70.3 | element 12 |
| 23 | -65.54087 | 16.319 | air |  |
| 24 | infinity | 1.5 | 1.5168 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 4.80528E-06 | -2.54101E-08 | 4.94759E-11 | -4.51789E-14 |
| 5 | -1 | 2.73459E-05 | 3.32316E-08 | 9.23524E-12 | -2.12635E-13 |
| 11 | 0 | -5.44666E-06 | -6.91574E-09 | -1.69497E-11 | 3.80992E-13 |
| 18 | 0 | -2.14682E-05 | 1.69238E-07 | -7.34656E-11 | -4.73585E-12 |
| 19 | 0 | 2.20572E-05 | 1.07214E-07 | 3.49803E-10 | -7.90497E-12 |
| 20 | 0 | 4.65831E-07 | 4.17596E-08 | -6.5721E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 17.92 | mm | 0.0717 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.4 deg, position 1 | 21.7 | mm | 0.434 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 46.31 | mm | 0.185 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 17.921 | mm | 0.0717 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 17.921 | mm | 0.0717 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
