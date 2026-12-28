# Zoom lens, 17 elements, 24.7 to 67.9 mm, f/2.92

- lens: US11906716B2/example-5
- source: US11906716B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 67.9
- f_number: 2.92
- half_field_deg: 42.58 to 17.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 17 elements and 5 aspheric surfaces. The focal
length is 24.7 to 67.9 mm at f/2.92, with a half field of 42.58 to 17.06 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d25 | d31 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 2.92 | 42.58 | 2 | 19.908 | 9.1 | 3.162 | 3.023 | 13.559174 |
| 2 | 50 | 2.92 | 22.62 | 21.443 | 6.376 | 3.184 | 2.189 | 10.499 | 26.939483 |
| 3 | 67.9 | 2.92 | 17.06 | 31.758 | 2 | 2 | 2 | 12.881 | 34.834693 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10957.49 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 273.2507 | 3.923 | 1.59319 / 67.9 | element 2 |
| 3 | -4164.8091 | 0.2 | air |  |
| 4 | 97.8909 | 5.85 | 1.816 / 46.59 | element 3 |
| 5 | 1686.5488 | d5 | air |  |
| 6 | 500 | 2 | 1.67798 / 54.89 | element 4, asphere |
| 7 | 19.6217 | 7.571 | air |  |
| 8 | -119.4257 | 1.2 | 1.59319 / 67.9 | element 5 |
| 9 | 74.2767 | 0.211 | air |  |
| 10 | 36.8572 | 5.028 | 1.85 / 27.03 | element 6 |
| 11 | 146.1931 | 4.217 | air |  |
| 12 | -25.9063 | 1.2 | 1.603 / 65.44 | element 7 |
| 13 | -48.322 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 31.8609 | 3.346 | 1.79504 / 28.69 | element 8, asphere |
| 16 | 60.3817 | 1.288 | air |  |
| 17 | 65.3208 | 3.503 | 1.49782 / 82.57 | element 9 |
| 18 | -22831.885 | d18 | air |  |
| 19 | 52.1943 | 4.361 | 1.82098 / 42.5 | element 10, asphere |
| 20 | -99.8775 | 0.663 | air |  |
| 21 | -484.1811 | 1.2 | 1.85478 / 24.8 | element 11 |
| 22 | 19.0497 | 8.079 | 1.49782 / 82.57 | element 12 |
| 23 | -86.9834 | 3.675 | air |  |
| 24 | 61.0249 | 5.155 | 1.80604 / 40.74 | element 13 |
| 25 | -60.8291 | d25 | air | asphere |
| 26 | -310.5249 | 2.912 | 1.94594 / 17.98 | element 14 |
| 27 | -59.5174 | 0.2 | air |  |
| 28 | -155.6589 | 1.2 | 1.7725 / 49.62 | element 15 |
| 29 | 30.4299 | 6.88 | air |  |
| 30 | -54.7368 | 1.3 | 1.9515 / 29.83 | element 16, asphere |
| 31 | 317.1233 | d31 | air |  |
| 32 | 72.152 | 4.819 | 1.83481 / 42.73 | element 17 |
| 33 | -315.4491 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.57412E-06 | -5.71627E-09 | 9.08385E-12 | -4.74214E-15 |
| 15 | 0 | -5.9045E-06 | 3.98445E-09 | -4.2992E-11 | 9.10161E-14 |
| 19 | 0 | -5.71112E-06 | -6.1617E-10 | 2.42198E-11 | -5.7194E-14 |
| 25 | 0 | 2.37352E-06 | -6.63258E-09 | -2.39696E-11 | 1.99908E-14 |
| 30 | 0 | -6.17314E-06 | -3.26346E-08 | 1.3262E-10 | -6.33629E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.56 | mm | 0.0542 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.58 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.94 | mm | 0.108 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.84 | mm | 0.139 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
