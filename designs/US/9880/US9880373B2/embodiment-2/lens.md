# Miniature camera lens, 5 elements, 5.99 mm, f/2.8

- lens: US9880373B2/embodiment-2
- source: US9880373B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 2.8
- half_field_deg: 25.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.99 mm at f/2.8, with a half field of 25.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.611 | 1.098 | 1.515 / 56.5 | element 1, asphere |
| 2 | -29.842 | 0 | air | asphere |
| 3 | infinity | 0.253 | air | stop |
| 4 | -4.909 | 0.24 | 1.66 / 20.4 | element 2, asphere |
| 5 | infinity | 0.135 | air | asphere |
| 6 | -5.406 | 0.32 | 1.66 / 20.4 | element 3, asphere |
| 7 | -8.069 | 0.806 | air | asphere |
| 8 | -8.415 | 1.135 | 1.544 / 56 | element 4, asphere |
| 9 | 4.039 | 0.196 | air | asphere |
| 10 | 6.153 | 0.731 | 1.66 / 20.4 | element 5, asphere |
| 11 | 12.452 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.5987 | 4.4978E-02 | -2.8449E-04 | 4.9676E-03 | -3.0291E-03 | 2.1836E-04 | 0 | 0 |
| 2 | 10 | 1.9102E-02 | -2.935E-02 | 1.208E-02 | -1.1846E-02 | 1.1314E-02 | 0 | 0 |
| 4 | -25.931 | 4.9028E-02 | -2.78E-01 | 5.4089E-01 | -7.4438E-01 | 6.7813E-01 | -2.6045E-01 | 0 |
| 5 | 0 | 2.2939E-02 | -4.2737E-01 | 2.5999E-01 | 3.8712E-01 | -5.2948E-01 | 1.6669E-01 | 0 |
| 6 | 0.00000000000000018992 | -1.7172E-02 | 3.9204E-02 | -1.3322E+00 | 3.5906E+00 | -3.7789E+00 | 1.4062E+00 | 1.8509E-08 |
| 7 | -1 | 8.0921E-02 | 4.9947E-02 | -2.2926E-01 | 7.2112E-01 | -7.8578E-01 | 2.8943E-01 | -5.8601E-07 |
| 8 | 0.83103 | -2.9569E-02 | -2.1878E-02 | 2.3826E-02 | -1.2924E-02 | 5.0207E-03 | -7.7064E-04 | 8.003E-06 |
| 9 | -31.636 | 3.262E-02 | -5.1966E-02 | 2.8496E-02 | -9.2634E-03 | 1.7871E-03 | -1.8903E-04 | 8.3346E-06 |
| 10 | -1.3963 | -1.0473E-02 | -2.6951E-02 | 1.6894E-02 | -4.8098E-03 | 7.4907E-04 | -6.1182E-05 | 1.9543E-06 |
| 11 | 0.000000030395 | -1.7398E-02 | -1.5236E-02 | 8.33E-03 | -1.9567E-03 | 2.6014E-04 | -1.9291E-05 | 6.0075E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.024 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.44 | mm | 0.0595 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -26.07 | mm | 0.209 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.62 | mm | 0.141 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
