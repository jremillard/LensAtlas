# Miniature camera lens, 5 elements, 3.7 mm, f/2

- lens: US10852514B2/embodiment-1
- source: US10852514B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.7 mm at f/2, with a half field of 39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.335 | air | stop |
| 2 | 1.39 | 0.559 | 1.518 / 63.5 | element 1, asphere |
| 3 | 7.996 | 0.141 | air | asphere |
| 4 | infinity | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | 5.259 | 0.163 | air | asphere |
| 6 | infinity | 0.186 | air |  |
| 7 | -19.714 | 0.389 | 1.568 / 46 | element 3, asphere |
| 8 | -33.214 | 0.401 | air | asphere |
| 9 | infinity | 0.476 | 1.556 / 57.5 | element 4, asphere |
| 10 | -2.388 | 0.946 | air | asphere |
| 11 | -4.064 | 0.356 | 1.556 / 57.5 | element 5, asphere |
| 12 | 2.308 | 0.2 | air | asphere |
| 13 | infinity | 0.145 | 1.517 / 64.2 |  |
| 14 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.73331 | 3.167E-02 | 1.5558E-02 | 2.4855E-02 | -1.3695E-01 | 2.087E-01 | -1.2902E-01 | 0 |
| 3 | 24.442 | -5.9185E-02 | -1.134E-02 | 2.1578E-01 | -5.4983E-01 | 5.5714E-01 | -2.3746E-01 | 0 |
| 4 | 0 | -6.1589E-02 | 2.5396E-01 | -1.2795E-01 | -2.0899E-01 | 3.9941E-01 | -1.8011E-01 | 0 |
| 5 | 30.717 | -2.8947E-02 | 1.9202E-01 | 1.7314E-01 | -8.7599E-01 | 1.1527E+00 | -4.747E-01 | 0 |
| 7 | -99 | -2.3454E-01 | 1.4663E-01 | -4.1852E-01 | 6.1467E-01 | -6.5168E-01 | 2.1733E-01 | 0 |
| 8 | -48.081 | -2.0281E-01 | -5.6855E-02 | 3.9775E-01 | -1.0916E+00 | 1.4799E+00 | -1.0515E+00 | 3.0552E-01 |
| 9 | 0 | -9.348E-02 | -1.2294E-01 | 2.3077E-01 | -4.8937E-01 | 6.5216E-01 | -5.5952E-01 | 3.0542E-01 |
| 10 | -8.1664 | -9.3615E-02 | 1.1489E-02 | -1.1111E-01 | 2.6351E-01 | -3.4807E-01 | 2.6795E-01 | -1.1315E-01 |
| 11 | -3.3195 | -2.2778E-01 | 1.0118E-01 | 1.3226E-02 | -2.6243E-02 | 1.0805E-02 | -2.3536E-03 | 2.9513E-04 |
| 12 | -12.596 | -1.0111E-01 | 4.1261E-02 | -9.334E-03 | 7.6097E-04 | 2.1307E-04 | -8.9554E-05 | 1.5231E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -9.1719E-02 | 1.117E-02 |
| 10 | 2.4122E-02 | -2.0184E-03 |
| 11 | -2.0132E-05 | 5.8049E-07 |
| 12 | -1.281E-06 | 4.2806E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.16 | mm | 0.0253 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.97 | mm | 0.0638 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -86.29 | mm | 0.69 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.29 | mm | 0.0343 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
