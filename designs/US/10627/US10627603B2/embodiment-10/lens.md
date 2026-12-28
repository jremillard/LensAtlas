# Miniature camera lens, 6 elements, 8.21 mm, f/2.3

- lens: US10627603B2/embodiment-10
- source: US10627603B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.21
- f_number: 2.3
- half_field_deg: 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 8.21 mm at f/2.3, with a half field of 19.4 degrees.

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
- Half field: 19.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.618 | 0.657 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.313 | 0.349 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 2.273 | 0.766 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1223.079 | 0.115 | air | asphere |
| 6 | 4.164 | 0.24 | 1.688 / 18.7 | element 3, asphere |
| 7 | 2.297 | 2.489 | air | asphere |
| 8 | -13.555 | 0.474 | 1.688 / 18.7 | element 4, asphere |
| 9 | -8.717 | 0.088 | air | asphere |
| 10 | 3.083 | 0.514 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.108 | 0.557 | air | asphere |
| 12 | 3.645 | 0.486 | 1.529 / 45.4 | element 6, asphere |
| 13 | 3.412 | 0.5 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 1.111 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.68013 | -1.0518E-02 | 3.929E-04 | -1.9244E-04 | -6.277E-05 | 1.6947E-06 | 0 | 0 |
| 2 | -2.9865 | -1.6621E-02 | 1.7109E-03 | -2.193E-03 | 4.3657E-04 | -2.6796E-05 | 0 | 0 |
| 4 | -0.66932 | -1.3965E-02 | 1.1602E-02 | -6.4967E-03 | 2.5792E-03 | -5.0968E-04 | 3.99E-05 | 0 |
| 5 | -90 | 3.1755E-02 | -7.0822E-03 | 2.1596E-03 | -4.4917E-04 | 4.3216E-04 | -1.0549E-04 | 0 |
| 6 | -21.495 | 8.1593E-03 | -2.2077E-02 | 1.1554E-02 | -2.8881E-03 | 6.7859E-04 | -1.014E-04 | 0 |
| 7 | -2.0477 | -3.3532E-02 | 6.7424E-03 | 9.6748E-04 | 1.4354E-04 | -3.161E-05 | 0 | 0 |
| 8 | 41.718 | 1.2133E-02 | -6.0619E-04 | -8.4285E-04 | 3.8381E-05 | 3.9131E-05 | 0 | 0 |
| 9 | -88.933 | -3.7659E-02 | 3.2447E-02 | -1.6408E-02 | 4.5853E-03 | -7.8647E-04 | 7.5684E-05 | -2.0569E-06 |
| 10 | -3.3496 | -8.1481E-02 | 2.8807E-02 | -1.0477E-02 | 2.1083E-03 | -2.6996E-04 | 1.3807E-05 | 1.543E-06 |
| 11 | -3.0076 | -4.8019E-02 | 1.1967E-02 | -1.9841E-03 | -2.4862E-04 | 1.308E-04 | -1.8751E-05 | 7.983E-07 |
| 12 | -0.60391 | -9.2224E-02 | 2.9448E-02 | -6.9722E-03 | 9.1197E-04 | -7.8541E-05 | 2.269E-06 | -9.1186E-08 |
| 13 | -11.733 | -5.9199E-02 | 1.645E-02 | -3.5297E-03 | 4.1657E-04 | -2.8975E-05 | 2.0785E-06 | -1.1343E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.21 | mm | 0.0328 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -148.85 | mm | 1.19 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.17 | mm | 0.0334 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.85 | mm | 0.0628 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 34.14 | mm | 0.273 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.06 | mm | 0.12 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -359.84 | mm | 2.88 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
