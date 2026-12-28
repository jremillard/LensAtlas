# Zoom lens, 12 elements, 24.72 to 67.9 mm, f/4

- lens: US11231566B2/example-5
- source: US11231566B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.9
- f_number: 4
- half_field_deg: 43.3 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 12 elements and 4
aspheric surfaces. The focal length is 24.72 to 67.9 mm at f/4, with a half field of 43.3 to 15.4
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
| 1 | 24.72 | 4 | 43.3 | 2 | 23.685 | 8.059 | 18.482 | 0.101 |
| 2 | 46.31 | 4 | 22.1 | 23.094 | 7.628 | 3.733 | 34.186 | 0.101 |
| 3 | 67.9 | 4 | 15.4 | 37.212 | 1 | 1 | 46.595 | 0.102 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.326 | 2.15 | 1.84666 / 23.8 | element 1 |
| 2 | 68.71728 | 8.6 | 1.755 / 52.3 | element 2 |
| 3 | -1041.5639 | d3 | air |  |
| 4 | -457.171 | 2 | 1.85135 / 40.1 | element 3 |
| 5 | 20.61283 | 7.414 | air | asphere |
| 6 | -71.55363 | 1.5 | 1.49782 / 82.6 | element 4 |
| 7 | 108.27671 | 0.1 | air |  |
| 8 | 42.73022 | 4.055 | 2.00069 / 25.5 | element 5 |
| 9 | 567.23839 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 49.74902 | 2.954 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -831.6807 | 5.492 | air |  |
| 13 | 119.77899 | 3 | 1.86074 / 23.1 | element 7 |
| 14 | -32.91562 | 0.1 | air |  |
| 15 | 788.35305 | 4.307 | 1.49782 / 82.6 | element 8 |
| 16 | -22.05418 | 1.5 | 1.86074 / 23.1 | element 9 |
| 17 | 30 | 3.522 | air |  |
| 18 | 41.01853 | 7 | 1.59201 / 67 | element 10, asphere |
| 19 | -22.23377 | d19 | air |  |
| 20 | 1063.6453 | 2.804 | 1.902 / 25.3 | element 11 |
| 21 | -64.43734 | 3.021 | air |  |
| 22 | -73.11499 | 1.5 | 1.80139 / 45.5 | element 12, asphere |
| 23 | 30.5344 | d23 | air |  |
| 24 | infinity | 1.5 | 1.5168 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 1.27904E-05 | 4.25474E-08 | -1.06207E-10 | 3.28727E-13 |
| 11 | 0 | -2.37429E-05 | -4.66597E-09 | -4.37585E-10 | 2.03678E-12 |
| 18 | 0 | -1.38634E-05 | 3.10542E-08 | -4.01477E-11 | 9.0145E-14 |
| 22 | 0 | -4.0448E-06 | -1.42432E-08 | 1.81173E-10 | -7.62702E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 20.082 | mm | 0.0803 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.3 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 46.31 | mm | 0.185 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 35.787 | mm | 0.143 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 48.197 | mm | 0.193 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
