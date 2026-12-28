# Miniature camera lens, 9 elements, 4.37 mm, f/1.48

- lens: US11106014B2/embodiment-1
- source: US11106014B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.37
- f_number: 1.48
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly comprising nine lenses of various refractive powers, image capturing unit and electronic
device". It has 9 elements and 16 aspheric surfaces. The focal length is 4.37 mm at f/1.48, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.435 | air | stop |
| 2 | 2.977 | 0.625 | 1.529 / 45.4 | element 1, asphere |
| 3 | -60.625 | 0.015 | air | asphere |
| 4 | 2.325 | 0.212 | 1.701 / 15.8 | element 2, asphere |
| 5 | 1.67 | 0.292 | air | asphere |
| 6 | infinity | 0.064 | air |  |
| 7 | 2.907 | 0.235 | 1.701 / 15.8 | element 3, asphere |
| 8 | 2.477 | 0.154 | air | asphere |
| 9 | 10.397 | 0.214 | 1.614 / 26 | element 4, asphere |
| 10 | -215.007 | 0.041 | air |  |
| 11 | 577.696 | 0.351 | 1.511 / 56.8 | element 5 |
| 12 | -13.297 | 0.036 | air | asphere |
| 13 | -13.576 | 0.712 | 1.493 / 61.2 | element 6, asphere |
| 14 | -4.625 | 0.092 | air | asphere |
| 15 | -2.082 | 0.335 | 1.614 / 26 | element 7, asphere |
| 16 | -2.695 | 0.015 | air | asphere |
| 17 | 1.577 | 0.446 | 1.516 / 48 | element 8, asphere |
| 18 | 2.372 | 0.734 | air | asphere |
| 19 | 1.774 | 0.372 | 1.516 / 48 | element 9, asphere |
| 20 | 1.119 | 0.5 | air | asphere |
| 21 | infinity | 0.145 | 1.517 / 64.2 |  |
| 22 | infinity | 0.567 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.0612 | -2.7002E-03 | -3.0946E-03 | 9.9028E-04 | -8.945E-04 | 3.7105E-04 | -9.3489E-05 | 0 |
| 3 | -90 | 2.2434E-02 | -1.7519E-02 | 5.0204E-03 | 3.6604E-03 | -2.8381E-03 | 5.6275E-04 | 0 |
| 4 | -13.319 | 2.3519E-02 | -6.1898E-02 | 2.5986E-02 | 2.8854E-03 | -5.3608E-03 | 1.2717E-03 | 0 |
| 5 | -4.4188 | -4.1772E-02 | 3.1773E-02 | -6.7094E-02 | 5.3709E-02 | -2.0893E-02 | 3.3168E-03 | 0 |
| 7 | -0.44406 | -1.1289E-01 | 4.555E-02 | -1.552E-02 | -2.1486E-02 | 1.3536E-02 | -2.3139E-03 | 0 |
| 8 | -2.83 | -1.3273E-01 | 6.8582E-02 | -4.7204E-02 | 1.7938E-02 | -6.9968E-04 | -5.9872E-04 | 0 |
| 9 | 17.597 | -6.3898E-02 | -3.5503E-03 | -8.6764E-03 | 2.4778E-02 | -1.0297E-02 | 1.2694E-03 | 0 |
| 12 | 50.154 | 5.9091E-02 | -1.877E-01 | 2.0355E-01 | -1.0737E-01 | 2.8068E-02 | -2.9037E-03 | 0 |
| 13 | 52.032 | 7.954E-02 | -1.8898E-01 | 2.001E-01 | -1.0834E-01 | 2.8649E-02 | -2.8743E-03 | -1.6039E-05 |
| 14 | 0.53332 | -1.9563E-01 | 1.8283E-01 | -1.1077E-01 | 4.8098E-02 | -1.4105E-02 | 2.2294E-03 | -1.1688E-04 |
| 15 | -3.0083 | -1.6101E-01 | 2.4602E-01 | -2.1299E-01 | 1.2125E-01 | -4.071E-02 | 7.3291E-03 | -5.5269E-04 |
| 16 | 0.33293 | -7.0267E-02 | 9.7102E-02 | -6.2434E-02 | 2.4087E-02 | -3.9697E-03 | 8.233E-05 | 2.6684E-05 |
| 17 | -4.0311 | 6.7284E-02 | -8.1389E-02 | 3.4291E-02 | -1.1688E-02 | 3.116E-03 | -4.8557E-04 | 6.3351E-06 |
| 18 | -1.0296 | 1.1337E-01 | -1.299E-01 | 5.7212E-02 | -1.5173E-02 | 2.5E-03 | -2.442E-04 | 1.2638E-05 |
| 19 | -4.6924 | -2.277E-01 | 1.0965E-01 | -3.9766E-02 | 1.0855E-02 | -1.8976E-03 | 1.8923E-04 | -8.9594E-06 |
| 20 | -3.3977 | -1.6317E-01 | 9.0748E-02 | -3.9504E-02 | 1.2314E-02 | -2.6493E-03 | 3.8174E-04 | -3.4766E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |
| 15 | 0 | 0 |
| 16 | 0 | 0 |
| 17 | 8.2931E-06 | -7.1273E-07 |
| 18 | -3.3268E-07 | 9.326E-09 |
| 19 | 6.1674E-08 | 6.3391E-09 |
| 20 | 1.7914E-06 | -3.9542E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.37 | mm | 0.0175 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.38 | mm | 0.043 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.76 | mm | 0.0781 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -30.86 | mm | 0.247 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.16 | mm | 0.129 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 25.45 | mm | 0.204 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.87 | mm | 0.111 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -18.84 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 7.65 | mm | 0.0612 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -7.28 | mm | 0.0582 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
