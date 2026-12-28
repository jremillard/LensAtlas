# Miniature camera lens, 9 elements, 5.68 mm, f/1.9

- lens: US11016272B2/example-1
- source: US11016272B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.68
- f_number: 1.9
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 9 elements and
18 aspheric surfaces. The focal length is 5.68 mm at f/1.9, with a half field of 39.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.449 | 0.735 | 1.5443 / 55.9 | element 1, asphere |
| 2 | 25.25 | 0.053 | air | stop, asphere |
| 3 | 3.873 | 0.232 | 1.6707 / 19.2 | element 2, asphere |
| 4 | 2.549 | 0.451 | air | asphere |
| 5 | 29.386 | 0.322 | 1.5443 / 55.9 | element 3, asphere |
| 6 | -78.645 | 0.164 | air | asphere |
| 7 | -15.45 | 0.368 | 1.5443 / 55.9 | element 4, asphere |
| 8 | -14.019 | 0.031 | air | asphere |
| 9 | 73.756 | 0.335 | 1.5443 / 55.9 | element 5, asphere |
| 10 | -22.136 | 0.084 | air | asphere |
| 11 | 10.71 | 0.32 | 1.5443 / 55.9 | element 6, asphere |
| 12 | 8.436 | 0.337 | air | asphere |
| 13 | -3.849 | 0.307 | 1.6707 / 19.2 | element 7, asphere |
| 14 | -3.685 | 0.103 | air | asphere |
| 15 | 5.77 | 0.593 | 1.5443 / 55.9 | element 8, asphere |
| 16 | 34.237 | 0.505 | air | asphere |
| 17 | 12.431 | 0.627 | 1.5443 / 55.9 | element 9, asphere |
| 18 | 2.241 | 0.28 | air | asphere |
| 19 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.774 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.1596 | -2.809E-05 | -1.763E-03 | 1.538E-03 | -1.234E-03 | 3.575E-04 | 2.314E-05 | -2.293E-05 |
| 2 | 0 | -2.103E-02 | 2.809E-02 | -1.854E-02 | 6.964E-03 | -1.155E-03 | -4.096E-05 | 1.997E-05 |
| 3 | -15.92 | -3.18E-02 | 3.591E-02 | -2.036E-02 | 7.277E-03 | -7.931E-04 | -2.521E-04 | 3.892E-05 |
| 4 | -10.55 | 2.966E-02 | -2E-02 | 1.781E-02 | -7.661E-03 | 2.505E-03 | -7.223E-04 | 2.167E-04 |
| 5 | -3340 | -5.173E-03 | -5.96E-03 | -4.977E-04 | -9.541E-04 | 5.056E-04 | 3.619E-04 | 1.287E-05 |
| 6 | 0 | -2.367E-02 | -4.644E-03 | -2.003E-03 | -1.931E-04 | 3.362E-04 | 1.312E-04 | 5.003E-05 |
| 7 | 0 | -1.139E-02 | -1.414E-02 | 2.12E-03 | 2.433E-04 | -4.45E-05 | 6.296E-05 | 1.362E-05 |
| 8 | 0 | -9.928E-03 | -1.849E-02 | -3.913E-05 | 1.469E-03 | 2.732E-05 | -2.115E-04 | -5.735E-07 |
| 9 | 0 | -2.701E-02 | -1.053E-02 | 6.084E-05 | -5.033E-04 | 5.285E-05 | 1.589E-04 | -5.141E-05 |
| 10 | 0 | -1.728E-02 | -1.322E-02 | -3.89E-04 | 1.106E-03 | 6.911E-05 | -1.77E-04 | 5.57E-05 |
| 11 | 0 | -6.285E-03 | -1.675E-02 | 1.414E-03 | -6.246E-04 | -1.6E-05 | 1.467E-04 | -3.402E-05 |
| 12 | 0 | -2.921E-02 | 1.024E-02 | -5.023E-03 | -1.718E-03 | 1.892E-03 | -4.964E-04 | 4.178E-05 |
| 13 | 1.722 | -1.581E-03 | 2.259E-02 | -1.508E-02 | 5.786E-03 | -1.06E-03 | 6.904E-05 | -4.463E-07 |
| 14 | -5.681 | -1.732E-02 | 2.294E-02 | -1.17E-02 | 3.418E-03 | -5.125E-04 | 3.017E-05 | -2.4E-07 |
| 15 | -1.545 | -8.4E-03 | 1.712E-03 | -2.78E-03 | 5.804E-04 | -9.58E-05 | 1.11E-05 | -4.282E-07 |
| 16 | 0 | 1.692E-02 | -4.024E-03 | -6.828E-04 | 1.79E-04 | -1.078E-05 | 1.733E-07 | -2.112E-09 |
| 17 | 6.588 | -8.207E-02 | 1.852E-02 | -2.344E-03 | 2.14E-04 | -1.42E-05 | 5.771E-07 | -1.023E-08 |
| 18 | -5.072 | -5.346E-02 | 1.438E-02 | -2.864E-03 | 3.587E-04 | -2.641E-05 | 1.028E-06 | -1.607E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.68 | mm | 0.0227 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.927 | mm | 0.0394 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.959 | mm | 0.0957 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 39.344 | mm | 0.315 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 254.929 | mm | 2.04 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 31.319 | mm | 0.251 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -76.822 | mm | 0.615 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 73.662 | mm | 0.589 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 12.656 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.133 | mm | 0.0411 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
