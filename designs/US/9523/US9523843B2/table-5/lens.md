# Zoom lens, 19 elements, 18.54 to 290.992 mm, f/4.11 to 5.4

- lens: US9523843B2/table-5
- source: US9523843B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 290.992
- f_number: 4.11 to 5.4
- half_field_deg: 39 to 2.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 19 elements and 3 aspheric surfaces. The focal length is 18.54 to
290.992 mm at f/4.11 to 5.4, with a half field of 39 to 2.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d28 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 18.53979 | 4.10702 | 38.99845 | 2.15153 | 40.45482 | 8.84506 | 39.116914 |
| 2 | 104.99746 | 5.39973 | 7.50128 | 45.02627 | 13.14016 | 1.9942 | 89.390474 |
| 3 | 290.99204 | 5.39939 | 2.73812 | 65.69297 | 2 | 1.5 | 99.166424 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.95945 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 65.81889 | 9.3 | 1.49782 / 82.52 | element 2 |
| 3 | -679.81898 | 0.1 | air |  |
| 4 | 66.63494 | 6.2 | 1.59319 / 67.87 | element 3 |
| 5 | 419.93083 | d5 | air |  |
| 6 | 162.32416 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 146.07537 | 1 | 1.834807 / 42.72 | element 5 |
| 8 | 16.13035 | 6.55 | air |  |
| 9 | -35.27597 | 1 | 1.882997 / 40.76 | element 6 |
| 10 | 60.44503 | 0.1 | air |  |
| 11 | 37.37226 | 5.2 | 1.84666 / 23.78 | element 7 |
| 12 | -32.72792 | 0.82143 | air |  |
| 13 | -23.94628 | 1 | 1.882997 / 40.76 | element 8 |
| 14 | -252.41497 | 2 | 1.80809 / 22.79 | element 9 |
| 15 | -72.44788 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 36.72216 | 3.3 | 1.59319 / 67.87 | element 10 |
| 18 | -118.19629 | 0.1 | air |  |
| 19 | 41.37679 | 3.15 | 1.48749 / 70.41 | element 11 |
| 20 | -92.34292 | 0.1 | air |  |
| 21 | 42.34033 | 3.8 | 1.48749 / 70.41 | element 12 |
| 22 | -41.00357 | 1 | 1.805181 / 25.43 | element 13 |
| 23 | 259.36092 | 3.81909 | air |  |
| 24 | -63.64853 | 1 | 1.8061 / 40.94 | element 14, asphere |
| 25 | 22 | 2.9 | 1.805181 / 25.43 | element 15 |
| 26 | 150.57815 | 4.2 | air |  |
| 27 | -45.82441 | 1 | 1.882997 / 40.76 | element 16 |
| 28 | -215.98952 | d28 | air |  |
| 29 | 77.17936 | 3.15 | 1.58913 / 61.16 | element 17, asphere |
| 30 | -37.11866 | 0.1 | air |  |
| 31 | -261.29488 | 1 | 1.882997 / 40.76 | element 18 |
| 32 | 39.98076 | 4.4 | 1.518229 / 58.93 | element 19 |
| 33 | -48.52092 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -6.7774 | 6.7998E-06 | -2.5273E-08 | 8.2615E-11 | -1.0286E-13 |
| 24 | 1.8196 | 4.5975E-06 | 4.2835E-09 | 0 | 0 |
| 29 | -7.5363 | -1.9531E-05 | 1.7905E-08 | -1.5507E-10 | 4.1377E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.53979 | mm | 0.0742 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.11693 | mm | 0.156 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.99845 deg, position 1 | 14.2 | mm | 0.284 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 104.99746 | mm | 0.42 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 89.39051 | mm | 0.358 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 290.99204 | mm | 1.16 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 99.16649 | mm | 0.397 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
