# Miniature camera lens, 6 elements, 3.66 mm, f/2.3

- lens: US9277152B2/embodiment-7
- source: US9277152B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.3
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.66 mm at f/2.3, with a half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.149 | air | stop |
| 2 | 1.933 | 0.376 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.723 | 0.1 | air | asphere |
| 4 | 1.278 | 0.286 | 1.535 / 56.3 | element 2, asphere |
| 5 | 1.668 | 0.194 | air | asphere |
| 6 | 8.755 | 0.484 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.616 | 0.088 | air | asphere |
| 8 | -1.738 | 0.572 | 1.632 / 23.4 | element 4, asphere |
| 9 | -3.771 | 0.241 | air | asphere |
| 10 | 6.803 | 0.348 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.942 | 0.05 | air | asphere |
| 12 | 1.678 | 0.995 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.541 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.1737 | 9.4005E-02 | 1.0564E-01 | -4.4882E-01 | 6.2072E-01 | -3.5856E-01 | 0 | 0 |
| 3 | 0.83939 | -4.1522E-01 | 1.0368E+00 | -2.0063E+00 | 2.0284E+00 | -9.1734E-01 | 0 | 0 |
| 4 | -0.26559 | -5.2757E-01 | 9.2669E-01 | -1.7029E+00 | 1.6718E+00 | -1.0763E+00 | 2.421E-01 | 0 |
| 5 | 1.6108 | -3.0377E-01 | 2.4474E-02 | 1.8196E-01 | -7.7985E-01 | 6.407E-01 | -2.0088E-01 | 0 |
| 6 | -10 | -1.5585E-01 | -7.7138E-02 | 1.405E-01 | 1.8712E-02 | -1.6464E-01 | 1.1954E-01 | 0 |
| 7 | 3 | -2.4621E-01 | -4.1437E-02 | 2.184E-01 | -1.3231E-01 | -1.9582E-02 | 7.2575E-02 | 0 |
| 8 | -0.44692 | -1.3907E-01 | 6.162E-02 | 3.9081E-01 | -8.0759E-01 | 6.2439E-01 | -1.473E-01 | 0 |
| 9 | -10 | -1.41E-01 | 2.745E-01 | -2.3249E-01 | 1.153E-01 | -3.2106E-02 | 8.7458E-03 | 0 |
| 10 | -10 | 8.0163E-02 | -2.1557E-01 | 1.4021E-01 | -4.7159E-02 | -6.8922E-03 | 6.2297E-03 | 0 |
| 11 | -10 | 1.4994E-01 | -3.2984E-01 | 3.0099E-01 | -1.7283E-01 | 6.0644E-02 | -1.1465E-02 | 8.7955E-04 |
| 12 | -4.2816 | -1.6002E-01 | 3.0103E-02 | 1.806E-02 | -1.0316E-02 | 2.2278E-03 | -2.1312E-04 | 3.9765E-06 |
| 13 | -0.93609 | -2.0706E-01 | 1.0031E-01 | -4.2569E-02 | 1.286E-02 | -2.4269E-03 | 2.5022E-04 | -1.0714E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.48 | mm | 0.0838 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.15 | mm | 0.0652 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.77 | mm | 0.0382 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.73 | mm | 0.0458 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18 | mm | 0.144 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 23.05 | mm | 0.184 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
