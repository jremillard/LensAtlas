# Zoom lens, 13 elements, 13.008 to 85.975 mm, f/3.43 to 6.25

- lens: US9964744B2/example-5
- source: US9964744B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.008 to 85.975
- f_number: 3.43 to 6.25
- half_field_deg: 43.55 to 7.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 10 aspheric surfaces. The focal length is 13.008 to 85.975 mm at
f/3.43 to 6.25, with a half field of 43.55 to 7.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13.008 | 3.427 | 43.55 | 0.8 | 14.973 | 2.504 | 2.005 | 15.406028 |
| 2 | 34.908 | 5.256 | 17.3 | 13.975 | 6.995 | 5.173 | 16.009 | 15.411817 |
| 3 | 85.975 | 6.248 | 7.25 | 30.372 | 2.3 | 7.699 | 20.413 | 15.416884 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.515 | 1.4 | 1.92286 / 20.88 | element 1 |
| 2 | 46.296 | 6.5 | 1.497 / 81.61 | element 2 |
| 3 | -2251.192 | 0.1 | air |  |
| 4 | 38.143 | 4.034 | 1.497 / 81.61 | element 3 |
| 5 | 109.792 | d5 | air |  |
| 6 | 76.964 | 1.2 | 1.883 / 40.76 | element 4 |
| 7 | 11 | 4.782 | air |  |
| 8 | -16.239 | 1.1 | 1.72903 / 54.04 | element 5, asphere |
| 9 | 24.458 | 0.124 | air | asphere |
| 10 | 19.498 | 2.5 | 1.92286 / 18.9 | element 6 |
| 11 | 202.369 | d11 | air |  |
| 12 | 10.124 | 3.155 | 1.497 / 81.54 | element 7, asphere |
| 13 | 116.156 | 0.5 | air | asphere |
| 14 | infinity | 0.5 | air | stop |
| 15 | 23.136 | 2.605 | 1.497 / 81.61 | element 8 |
| 16 | -13.808 | 0.8 | 1.834 / 37.16 | element 9 |
| 17 | -86.427 | 0.3 | air |  |
| 18 | 120.584 | 2.02 | 1.51633 / 64.14 | element 10, asphere |
| 19 | -15.324 | d19 | air | asphere |
| 20 | 21.397 | 1.5 | 1.801 / 34.97 | element 11 |
| 21 | 10.272 | 2.054 | air |  |
| 22 | -19 | 1.163 | 1.53071 / 55.69 | element 12, asphere |
| 23 | -37.268 | d23 | air | asphere |
| 24 | -87.836 | 5.838 | 1.4971 / 81.56 | element 13, asphere |
| 25 | -16.656 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -5.8486E-05 | 2.1361E-06 | -6.7603E-09 | -8.36E-11 | 0 |
| 9 | 0 | -3.0734E-05 | 2.0841E-06 | -8.3797E-10 | -1.5434E-10 | 0 |
| 12 | 0 | -8.8696E-05 | -5.4474E-09 | -1.5725E-08 | -5.3981E-10 | -3.7672E-11 |
| 13 | 0 | -6.5884E-05 | 2.3683E-07 | -7.443E-08 | -9.1796E-10 | -1.5468E-11 |
| 18 | 0 | -2.4335E-04 | -4.1268E-06 | 8.8748E-08 | 0 | 0 |
| 19 | 0 | 7.0518E-05 | -3.4462E-06 | 1.4111E-07 | 0 | 0 |
| 22 | 0 | -8.8896E-05 | -1.2543E-06 | -1.1031E-07 | 1.2161E-09 | 0 |
| 23 | 0 | -9.4396E-05 | 1.3516E-06 | -1.4983E-07 | 2.0318E-09 | 0 |
| 24 | 0 | -5.842E-05 | 5.222E-07 | -1.013E-09 | -2.057E-12 | 0 |
| 25 | 0 | -2.7676E-05 | 2.3776E-07 | 8.3898E-10 | -4.3955E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.008 | mm | 0.052 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.405 | mm | 0.0616 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.55 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 34.908 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.405 | mm | 0.0616 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 85.975 | mm | 0.344 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.405 | mm | 0.0616 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
