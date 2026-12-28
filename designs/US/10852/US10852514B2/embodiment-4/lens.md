# Miniature camera lens, 5 elements, 3.67 mm, f/2.1

- lens: US10852514B2/embodiment-4
- source: US10852514B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.67
- f_number: 2.1
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.67 mm at f/2.1, with a half field of 40.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 380 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.336 | air | stop |
| 2 | 1.332 | 0.574 | 1.545 / 56.1 | element 1, asphere |
| 3 | 6.064 | 0.105 | air | asphere |
| 4 | -17.651 | 0.2 | 1.669 / 19.4 | element 2, asphere |
| 5 | 6.271 | 0.144 | air | asphere |
| 6 | infinity | 0.137 | air |  |
| 7 | 38.079 | 0.379 | 1.566 / 37.4 | element 3, asphere |
| 8 | -34.649 | 0.475 | air | asphere |
| 9 | 380.223 | 0.495 | 1.544 / 56 | element 4, asphere |
| 10 | -2.528 | 0.851 | air | asphere |
| 11 | -1.336 | 0.34 | 1.534 / 55.9 | element 5, asphere |
| 12 | -77.594 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.232 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.60663 | 3.2744E-02 | 2.9569E-02 | -1.2027E-03 | -6.8675E-02 | 1.5537E-01 | -1.0643E-01 | 0 |
| 3 | 23.708 | -1.0028E-01 | 3.0427E-02 | 3.1869E-01 | -9.2225E-01 | 1.1214E+00 | -5.6219E-01 | 0 |
| 4 | 88.925 | -1.0692E-01 | 3.7313E-01 | -7.5097E-03 | -9.6977E-01 | 1.5362E+00 | -7.9149E-01 | 0 |
| 5 | 45.822 | -5.9485E-02 | 3.7299E-01 | -5.2555E-02 | -7.8252E-01 | 1.2683E+00 | -4.9151E-01 | 0 |
| 7 | 44.623 | -2.6301E-01 | 2.9954E-01 | -9.6284E-01 | 1.9192E+00 | -2.371E+00 | 1.322E+00 | 0 |
| 8 | 20 | -2.3141E-01 | 3.1134E-01 | -1.0734E+00 | 2.1973E+00 | -2.6176E+00 | 1.6375E+00 | -3.886E-01 |
| 9 | -4.5 | -1.1998E-01 | 1.7088E-01 | -5.7968E-01 | 9.9579E-01 | -1.0582E+00 | 6.9889E-01 | -2.7318E-01 |
| 10 | -19.924 | -1.6293E-01 | 1.876E-01 | -2.3341E-01 | 1.7738E-01 | -6.2006E-02 | 4.0366E-03 | 3.4939E-03 |
| 11 | -1.0183 | 3.9826E-02 | -1.2292E-01 | 1.4517E-01 | -7.621E-02 | 2.3012E-02 | -4.2765E-03 | 4.8359E-04 |
| 12 | -10.086 | 3.6361E-02 | -9.9241E-02 | 7.6441E-02 | -3.323E-02 | 9.0145E-03 | -1.5606E-03 | 1.6751E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 5.7839E-02 | -5.1363E-03 |
| 10 | -9.9146E-04 | 8.3546E-05 |
| 11 | -3.0481E-05 | 8.1733E-07 |
| 12 | -1.0111E-05 | 2.6072E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.89 | mm | 0.0551 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 32.11 | mm | 0.257 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.62 | mm | 0.037 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.55 | mm | 0.0204 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
