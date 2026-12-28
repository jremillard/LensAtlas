# Zoom lens, 15 elements, 32.97 to 62.32 mm, f/4.12

- lens: US10191246B2/example-2
- source: US10191246B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.97 to 62.32
- f_number: 4.12
- half_field_deg: 39.6 to 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 5 aspheric surfaces. The focal length is 32.97 to 62.32 mm at f/4.12, with a half field
of 39.6 to 23.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d21 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 32.97 | 4.12 | 39.6 | 0.6 | 13.28 | 1.93 | 2.01 | -0.005455 |
| 2 | 45.33 | 4.12 | 30.5 | 7.62 | 6.4 | 3.3 | 13.31 | -0.008156 |
| 3 | 62.32 | 4.12 | 23.2 | 22.71 | 1.44 | 4.87 | 22.44 | -0.004549 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.6719 | 1.72 | 1.80518 / 25.42 | element 1 |
| 2 | 50.5979 | 7.8385 | 1.883 / 40.76 | element 2 |
| 3 | 154.3548 | d3 | air |  |
| 4 | 83.1317 | 1.35 | 1.83481 / 42.72 | element 3 |
| 5 | 21.2582 | 0.5169 | 1.51876 / 54.04 | element 4 |
| 6 | 19.2675 | 12.5504 | air | asphere |
| 7 | -74.4421 | 1.5754 | 1.51823 / 58.9 | element 5 |
| 8 | 36.1088 | 5.2849 | 1.85478 / 24.8 | element 6 |
| 9 | -263.4947 | 8.1268 | air |  |
| 10 | -40.0605 | 1.1994 | 1.65412 / 39.62 | element 7 |
| 11 | -98.9022 | d11 | air |  |
| 12 | 22.051 | 6.4301 | 1.43875 / 94.66 | element 8 |
| 13 | -51.1808 | 2.1645 | air |  |
| 14 | infinity | 3.8746 | air | stop |
| 15 | -177.9387 | 1.9493 | 1.73077 / 40.5 | element 9, asphere |
| 16 | 272.5702 | 2.3888 | air | asphere |
| 17 | infinity | 1.4815 | 1.71736 / 29.52 | element 10 |
| 18 | 52.3113 | 3.696 | air |  |
| 19 | 51.4436 | 1.5391 | 1.55032 / 75.5 | element 11 |
| 20 | 24.1448 | 10.2048 | 1.497 / 81.54 | element 12 |
| 21 | -20.6451 | d21 | air |  |
| 22 | 66.6515 | 4.3269 | 1.51633 / 64.06 | element 13, asphere |
| 23 | 46.1586 | 12.0443 | air | asphere |
| 24 | -22.0672 | 1.2 | 1.58144 / 40.77 | element 14 |
| 25 | -87.9585 | d25 | air |  |
| 26 | -151.7991 | 6.0143 | 1.881 / 40.14 | element 15 |
| 27 | -51.1437 | 25.6352 | air |  |
| 28 | infinity | 3.25 | 1.5168 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | -0.25888278 | -1.7389837E-08 | -1.9597758E-06 | 5.8802576E-08 | 7.9457353E-08 | -1.6583562E-08 | 1.2622025E-09 | -1.2825924E-11 |
| 15 | 1.020754 | -2.5098655E-05 | -3.2799656E-06 | 5.7883139E-07 | -4.4686857E-09 | -4.6686468E-09 | -3.55812E-10 | 1.6600757E-10 |
| 16 | -0.40534519 | 1.2006648E-05 | -3.4983574E-06 | 4.8732222E-07 | 1.1773132E-07 | -3.2552494E-08 | 1.9210944E-09 | 2.4177991E-10 |
| 22 | -4.6032473 | 2.8056239E-05 | 1.9052128E-07 | -3.6237577E-07 | 4.6510292E-08 | -1.742815E-10 | -1.2392166E-10 | -2.7543075E-11 |
| 23 | -0.47899488 | 4.0242261E-05 | -2.3351004E-06 | 3.1874211E-07 | -4.0393713E-08 | 3.1850594E-09 | 1.9921748E-10 | -5.0458294E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 6 | -3.7046301E-12 | 2.519676E-13 | -1.5032056E-14 | 1.15025E-15 | -5.0926332E-17 | 8.414417E-19 |
| 15 | -1.5302279E-11 | 6.7532521E-13 | -1.2185754E-13 | 2.1490489E-14 | -1.5139754E-15 | 3.7382788E-17 |
| 16 | -2.5528015E-11 | -2.8615796E-12 | 5.7036058E-13 | -3.218322E-14 | 5.8964551E-16 | 1.7285526E-18 |
| 22 | 2.0501976E-12 | 1.9906423E-13 | -1.9644604E-14 | 9.6224091E-17 | 2.9255887E-17 | -6.5500777E-19 |
| 23 | 1.8396536E-12 | 8.2348129E-14 | -1.1535724E-14 | 1.5495355E-15 | -1.1485202E-16 | 2.8367919E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.97 | mm | 0.132 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 45.33 | mm | 0.181 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 62.32 | mm | 0.249 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
