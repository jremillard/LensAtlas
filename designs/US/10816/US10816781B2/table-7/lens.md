# Zoom lens, 16 elements, 4.43 to 297.466 mm, f/2.61 to 5.86

- lens: US10816781B2/table-7
- source: US10816781B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 297.466
- f_number: 2.61 to 5.86
- half_field_deg: 43.06 to 0.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 16 elements and 3 aspheric surfaces. The focal length is 4.43
to 297.466 mm at f/2.61 to 5.86, with a half field of 43.06 to 0.76 degrees. The table gives 3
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
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d23 | d26 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.60507 | 43.06494 | 0.75 | 49.83252 | 2.84198 | 8.01801 | 5.53948 | 0.391652 |
| 2 | 35.716 | 4.87201 | 6.33115 | 53.27134 | 21.1673 | 6.26878 | 26.71375 | 1 | 0.413306 |
| 3 | 297.466 | 5.85857 | 0.76345 | 81.00337 | 1 | 18.8277 | 20.84323 | 0.30769 | 0.456721 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.3815 | 2.3 | 1.8044 / 39.61 | element 1 |
| 2 | 71.5047 | 7.7255 | 1.437 / 95.1 | element 2 |
| 3 | -765.8864 | 0.1 | air |  |
| 4 | 74.8004 | 6.0964 | 1.4978 / 82.57 | element 3 |
| 5 | 465.0253 | 0.1 | air |  |
| 6 | 86.8705 | 5.2 | 1.4978 / 82.57 | element 4 |
| 7 | 390.6162 | d7 | air |  |
| 8 | 101.8391 | 1 | 1.788 / 47.35 | element 5 |
| 9 | 13.95 | 5.7 | air |  |
| 10 | -26.162 | 0.8 | 1.8348 / 42.73 | element 6 |
| 11 | 19.4555 | 0.1 | air |  |
| 12 | 19.0787 | 3.2308 | 1.9229 / 20.88 | element 7 |
| 13 | -66.5101 | 1.1878 | air |  |
| 14 | -17.6024 | 0.7 | 1.6968 / 55.52 | element 8 |
| 15 | -108.509 | d15 | air |  |
| 16 | infinity | 0.1 | air | stop |
| 17 | 10.401 | 3.15 | 1.5533 / 71.68 | element 9, asphere |
| 18 | -28.5808 | 2.0669 | air | asphere |
| 19 | -293.1983 | 1 | 1.883 / 40.66 | element 10 |
| 20 | 10.3933 | 1.5 | air |  |
| 21 | 16.1238 | 1 | 1.7859 / 44.17 | element 11 |
| 22 | 34.1322 | 3 | 1.4978 / 82.57 | element 12 |
| 23 | -14.4033 | d23 | air |  |
| 24 | 743.7882 | 1.5 | 1.5317 / 48.78 | element 13 |
| 25 | 8.1699 | 1 | 1.4978 / 82.57 | element 14 |
| 26 | 16.675 | d26 | air |  |
| 27 | 28.4599 | 2.0005 | 1.5891 / 61.25 | element 15, asphere |
| 28 | -20 | 0.5 | 1.7174 / 29.57 | element 16 |
| 29 | -31.8276 | d29 | air |  |
| 30 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 31 | infinity | 0.85 | air |  |
| 32 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.2213 | -4.4127E-05 | 2.5417E-07 | 6.1315E-09 | 0 |
| 18 | 0 | 1.2195E-04 | -4.0857E-08 | 7.2014E-09 | -6.1745E-11 |
| 27 | -35.1326 | 1.0673E-04 | -3.2846E-06 | 5.1727E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 35.716 | mm | 0.143 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 297.466 | mm | 1.19 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.149 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
