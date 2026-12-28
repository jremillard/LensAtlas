# Zoom lens, 11 elements, 9.38 to 24.48 mm, f/1.86 to 2.9

- lens: US11789246B2/table-6
- source: US11789246B2
- example: Table 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.38 to 24.48
- f_number: 1.86 to 2.9
- half_field_deg: 50.71 to 23.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 11 elements and 6 aspheric surfaces. The focal length is 9.38
to 24.48 mm at f/1.86 to 2.9, with a half field of 50.71 to 23.83 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.38 | 1.86 | 50.71 | 33.328 | 6.395 | 2.448 | 7.233 | 2.496025 |
| 2 | 15.16 | 2.34 | 37.08 | 17.273 | 1.496 | 6.207 | 10.691 | 2.496241 |
| 3 | 24.48 | 2.9 | 23.83 | 3.918 | 1.496 | 12.351 | 15.061 | 2.497232 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.635 | 1.904 | 1.6935 / 53.2 | element 1 |
| 2 | 12.692 | 12.707 | air | asphere |
| 3 | -43.961 | 1.36 | 1.5891 / 61.2 | element 2 |
| 4 | 94.705 | 0.204 | air | asphere |
| 5 | 36.364 | 3.4 | 2.0007 / 25.5 | element 3 |
| 6 | 137.48 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 19.25 | 4.42 | 1.7433 / 49.3 | element 4, asphere |
| 9 | -87.249 | 2.324 | air | asphere |
| 10 | 42.229 | 2.924 | 1.5932 / 67.9 | element 5 |
| 11 | -42.229 | 0.952 | 1.738 / 32.3 | element 6 |
| 12 | 16.308 | 3.907 | air |  |
| 13 | 28.541 | 0.952 | 1.7283 / 28.4 | element 7 |
| 14 | 19.153 | 4.624 | 1.4971 / 81.5 | element 8 |
| 15 | -24.109 | d15 | air | asphere |
| 16 | 378.265 | 1.088 | 1.7433 / 49.3 | element 9 |
| 17 | 32.168 | d17 | air | asphere |
| 18 | 39.13 | 4.216 | 1.8348 / 42.7 | element 10 |
| 19 | -74.718 | 1.224 | 1.6889 / 31.2 | element 11 |
| 20 | -262.292 | 5.937 | air |  |
| 21 | infinity | 2.123 | 1.5168 / 63.9 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.488 | 1.078E-04 | -3.224E-07 | 1.13E-09 | -1.639E-12 |
| 4 | 0 | 1.127E-05 | 9.434E-09 | -3.189E-11 | 1.816E-13 |
| 8 | -1.946 | 2.454E-05 | 1.313E-08 | 0 | 0 |
| 9 | 0 | 1.85E-05 | -1.161E-08 | 0 | 0 |
| 15 | 0 | 1.532E-05 | 1.146E-07 | -3.308E-10 | 1.869E-12 |
| 17 | 0 | 1.514E-05 | -3.425E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.38 | mm | 0.0375 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 15.16 | mm | 0.0606 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 24.48 | mm | 0.0979 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
