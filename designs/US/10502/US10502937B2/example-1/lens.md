# Zoom lens, 14 elements, 3.879 to 54.897 mm, f/1.62 to 3.27

- lens: US10502937B2/example-1
- source: US10502937B2
- example: Example 1, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.879 to 54.897
- f_number: 1.62 to 3.27
- half_field_deg: 46.05 to 3.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 14 elements and 8 aspheric surfaces. The focal length is
3.879 to 54.897 mm at f/1.62 to 3.27, with a half field of 46.05 to 3.8 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.879 | 1.618 | 46.05 | 0.603 | 44.183 | 16.443 | 1.8 | 7.981 | 3.50721 |
| 2 | 13.893 | 2.749 | 14.55 | 22.474 | 22.312 | 1.397 | 7.622 | 17.205 | 3.5075 |
| 3 | 54.897 | 3.267 | 3.8 | 43.51 | 1.276 | 1.198 | 19.144 | 5.882 | 3.506752 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.888 | 1.6 | 1.92119 / 23.96 | element 1 |
| 2 | 33.816 | 6 | 1.6968 / 55.53 | element 2 |
| 3 | 93.839 | 0.25 | air |  |
| 4 | 50.074 | 3.95 | 1.90043 / 37.37 | element 3 |
| 5 | 182.722 | d5 | air |  |
| 6 | 129.581 | 0.95 | 1.734 / 51.47 | element 4 |
| 7 | 10.626 | 6.85 | air |  |
| 8 | -24.505 | 0.8 | 1.8061 / 40.92 | element 5, asphere |
| 9 | 18.035 | 4.64 | air | asphere |
| 10 | 66.156 | 3.4 | 1.92119 / 23.96 | element 6 |
| 11 | -46.676 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 23.155 | 5.524 | 1.8061 / 40.92 | element 7, asphere |
| 14 | -98.693 | 3.934 | air | asphere |
| 15 | 18.761 | 3.2 | 1.497 / 81.54 | element 8 |
| 16 | -933.988 | 1 | 1.92119 / 23.96 | element 9 |
| 17 | 13.426 | 1 | air |  |
| 18 | 20.814 | 3.9 | 1.64 / 60.08 | element 10 |
| 19 | -35.161 | d19 | air |  |
| 20 | -29.981 | 0.5 | 1.59201 / 67.02 | element 11, asphere |
| 21 | 16.255 | d21 | air | asphere |
| 22 | 14.288 | 3.88 | 1.58313 / 59.38 | element 12, asphere |
| 23 | -40.359 | 1 | air | asphere |
| 24 | 20.801 | 1 | 1.95375 / 32.32 | element 13 |
| 25 | 8.9 | 6.031 | 1.618 / 63.4 | element 14 |
| 26 | -31.832 | 1 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.7482E-04 | -2.4934E-06 | 1.092E-08 |
| 9 | 0 | 6.8473E-05 | -2.7581E-06 | 1.4844E-08 |
| 13 | 0 | -8.7499E-06 | 2.9691E-08 | -9.9775E-10 |
| 14 | 0 | 8.0659E-06 | 1.1496E-09 | -9.9167E-10 |
| 20 | 0 | 2.2878E-05 | -4.7492E-08 | 0 |
| 21 | 0 | -4.7326E-06 | -4.0833E-07 | 0 |
| 22 | 0 | 8.8542E-06 | 4.842E-08 | -5.7167E-09 |
| 23 | 0 | 1.2194E-04 | -3.1253E-07 | -4.658E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.879 | mm | 0.0155 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.837 | mm | 0.0193 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.05 deg, position 1 | 3.75 | mm | 0.075 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 13.893 | mm | 0.0556 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.837 | mm | 0.0193 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 54.897 | mm | 0.22 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.837 | mm | 0.0274 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
