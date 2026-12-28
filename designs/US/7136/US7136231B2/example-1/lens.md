# Zoom lens, 17 elements, 31.169 to 299.993 mm, f/3.6 to 6.6

- lens: US7136231B2/example-1
- source: US7136231B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.169 to 299.993
- f_number: 3.6 to 6.6
- half_field_deg: 36.15 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements and 4
aspheric surfaces. The focal length is 31.169 to 299.993 mm at f/3.6 to 6.6, with a half field of
36.15 to 4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 31.169 | 3.6 | 36.15 | 1.692 | 27.147 | 4.956 | 46.218471 |
| 2 | 112.18 | 5.6 | 10.5 | 38.508 | 12.174 | 0.91 | 82.188578 |
| 3 | 299.993 | 6.6 | 4 | 62.092 | 1.502 | 0.033 | 100.100133 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.0762 | 2 | 1.79504 / 28.56 | element 1 |
| 2 | 74.711 | 8 | 1.49782 / 82.52 | element 2 |
| 3 | -301.449 | 0.1 | air |  |
| 4 | 62.5606 | 5.2 | 1.49782 / 82.52 | element 3 |
| 5 | 174.0263 | d5 | air |  |
| 6 | 133.1122 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 110 | 1 | 1.7725 / 49.61 | element 5 |
| 8 | 18.5937 | 4.8 | air |  |
| 9 | -68.9214 | 1 | 1.83481 / 42.72 | element 6 |
| 10 | 80.9399 | 0.1 | air |  |
| 11 | 31.2602 | 4.2 | 1.80809 / 22.76 | element 7 |
| 12 | -61.8236 | 1.2 | air |  |
| 13 | -26.3434 | 1 | 1.7725 / 49.61 | element 8 |
| 14 | 302.0857 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 32 | 3.5 | 1.72916 / 54.66 | element 9 |
| 17 | -631.6375 | 0.1 | air |  |
| 18 | 21.1207 | 4 | 1.49782 / 82.52 | element 10 |
| 19 | 248.3602 | 1 | 1.834 / 37.17 | element 11 |
| 20 | 28.9425 | 3 | air |  |
| 21 | 49.5392 | 3 | 1.74442 / 49.52 | element 12, asphere |
| 22 | -39.8231 | 1 | 1.84666 / 23.78 | element 13 |
| 23 | -121.9266 | 3 | air |  |
| 24 | -26.5552 | 1 | 1.83481 / 42.72 | element 14 |
| 25 | -220.0557 | d25 | air |  |
| 26 | 53.1534 | 4 | 1.6779 / 55.34 | element 15, asphere |
| 27 | -20.406 | 0.1 | air | asphere |
| 28 | -117.6204 | 4 | 1.64769 / 33.8 | element 16 |
| 29 | -14.2583 | 1 | 1.83481 / 42.72 | element 17 |
| 30 | 71.3854 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 63.5192 | 7.6611E-07 | 1.7093E-09 | -2.1081E-11 | 1.0148E-13 |
| 21 | -2.0025 | -5.4592E-07 | -3.975E-09 | 2.0368E-11 | 1.8147E-13 |
| 26 | -20.8163 | 1.9335E-07 | -2.0631E-08 | 1.4059E-10 | 0 |
| 27 | -0.6171 | 6.9273E-06 | -1.0557E-08 | 1.5108E-10 | -3.988E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.169 | mm | 0.125 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.216 | mm | 0.185 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 112.18 | mm | 0.449 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 82.184 | mm | 0.329 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 299.993 | mm | 1.2 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 100.098 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
