# Zoom lens, 10 elements, 12.243 to 48.956 mm, f/3.64 to 6.48

- lens: US8711489B2/example-1-2
- source: US8711489B2
- example: Numerical Example 1-2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.243 to 48.956
- f_number: 3.64 to 6.48
- half_field_deg: 44.85 to 12.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 10 elements and 6 aspheric
surfaces. The focal length is 12.243 to 48.956 mm at f/3.64 to 6.48, with a half field of 44.85 to
12.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 12.243 | 3.64 | 44.855 | 6.6446 | 30.0675 | 3.8142 | 6.8162 |
| 2 | 24.463 | 5.21 | 23.84 | 9.3245 | 12.3503 | 7.9355 | 17.732 |
| 3 | 48.956 | 6.48 | 12.23 | 5.9114 | 1.5559 | 19.7513 | 20.1237 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.2207 | 2.14 | 1.7725 / 49.6 | element 1 |
| 2 | 16.3269 | 5.12 | air |  |
| 3 | 41.8793 | 1.5 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 14.4691 | 3.85 | air | asphere |
| 5 | 23.9939 | 3.8 | 1.8081 / 22.76 | element 3 |
| 6 | 103.8698 | d6 | air |  |
| 7 | -24.8418 | 1.2 | 1.741 / 52.64 | element 4 |
| 8 | -100 | d8 | air |  |
| 9 | 14.0498 | 4.3 | 1.58313 / 59.38 | element 5, asphere |
| 10 | -31.7996 | 1.3 | air | asphere |
| 11 | infinity | 1.9 | air | stop |
| 12 | 179.0098 | 1 | 1.834 / 37.16 | element 6 |
| 13 | 10.8826 | 5 | 1.497 / 81.54 | element 7 |
| 14 | -18.939 | d14 | air |  |
| 15 | 128.8505 | 1 | 1.83481 / 42.71 | element 8 |
| 16 | 15.2795 | 1.58 | air |  |
| 17 | 37.2148 | 2 | 1.53071 / 55.69 | element 9, asphere |
| 18 | 57.5081 | d18 | air | asphere |
| 19 | -75.0639 | 2.48 | 1.75211 / 25.05 | element 10 |
| 20 | -23.7233 | 11.1634 | air |  |
| 21 | infinity | 4.08 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 1.2447 | 2.0075E-05 | -2.7611E-07 | 2.4894E-10 | 3.5331E-12 | -9.3037E-15 |
| 4 | -1.0662 | 2.1822E-05 | -3.0982E-07 | -1.7795E-09 | 1.984E-11 | -5.0306E-14 |
| 9 | 0 | -3.8287E-05 | -4.3941E-08 | 1.5034E-10 | 1.3526E-11 | 0 |
| 10 | 0 | 6.6094E-05 | -2.9345E-08 | -1.6201E-09 | 3.6897E-11 | 0 |
| 17 | -82.6051 | 2.9743E-04 | -7.3765E-06 | 9.2595E-08 | -8.7606E-10 | 0 |
| 18 | -271.4873 | 2.8604E-04 | -6.8173E-06 | 8.5146E-08 | -7.3142E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.243 | mm | 0.049 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.6 | mm | 0.0584 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.855 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.463 | mm | 0.0979 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.6 | mm | 0.0584 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 48.956 | mm | 0.196 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.6 | mm | 0.0584 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
