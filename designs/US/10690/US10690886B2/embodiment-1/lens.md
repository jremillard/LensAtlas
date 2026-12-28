# Miniature camera lens, 7 elements, 4.19 mm, f/1.75

- lens: US10690886B2/embodiment-1
- source: US10690886B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.19
- f_number: 1.75
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 4.19 mm at f/1.75, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.43 | air | stop |
| 2 | 1.801 | 0.662 | 1.545 / 56 | element 1, asphere |
| 3 | 8.069 | 0.035 | air | asphere |
| 4 | 3.248 | 0.25 | 1.671 / 19.3 | element 2, asphere |
| 5 | 2.437 | 0.364 | air | asphere |
| 6 | -34.463 | 0.25 | 1.671 / 19.3 | element 3, asphere |
| 7 | 21.129 | 0.12 | air | asphere |
| 8 | 6.2 | 0.489 | 1.544 / 55.9 | element 4, asphere |
| 9 | 8.882 | 0.195 | air | asphere |
| 10 | 4.704 | 0.28 | 1.584 / 28.2 | element 5, asphere |
| 11 | 3.126 | 0.133 | air | asphere |
| 12 | 9.473 | 0.595 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.598 | 0.416 | air | asphere |
| 14 | -5.451 | 0.35 | 1.515 / 56.5 | element 7, asphere |
| 15 | 1.625 | 0.4 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.35677 | 7.7721E-03 | -1.3172E-02 | 8.5405E-02 | -2.6562E-01 | 4.812E-01 | -5.2952E-01 | 3.4664E-01 |
| 3 | 20.519 | -2.6482E-01 | 8.4909E-01 | -1.8611E+00 | 2.8482E+00 | -3.0432E+00 | 2.206E+00 | -1.033E+00 |
| 4 | -0.65838 | -2.8505E-01 | 8.231E-01 | -1.7109E+00 | 2.5658E+00 | -2.72E+00 | 1.9918E+00 | -9.6346E-01 |
| 5 | -0.94845 | -6.7345E-02 | 1.2789E-02 | 5.4235E-01 | -2.2519E+00 | 4.7616E+00 | -6.0497E+00 | 4.662E+00 |
| 6 | 10 | -3.0411E-02 | -2.1207E-02 | 1.4167E-01 | -7.0497E-01 | 1.6563E+00 | -2.3571E+00 | 2.044E+00 |
| 7 | -87.919 | -3.8819E-02 | -3.8906E-02 | 3.0693E-01 | -8.8942E-01 | 1.3828E+00 | -1.2603E+00 | 6.569E-01 |
| 8 | -38.034 | -7.2153E-02 | -7.6564E-03 | 1.5134E-02 | 8.2174E-02 | -4.3049E-01 | 7.5931E-01 | -7.0703E-01 |
| 9 | -71.69 | -7.34E-02 | -1.2368E-01 | 3.982E-01 | -9.4399E-01 | 1.3407E+00 | -1.2164E+00 | 6.9534E-01 |
| 10 | -0.41045 | -1.9738E-01 | 1.2943E-01 | -2.0435E-01 | 3.9604E-01 | -6.5733E-01 | 6.3037E-01 | -3.2791E-01 |
| 11 | -32.677 | -8.8848E-02 | -9.8787E-02 | 2.0034E-01 | -2.0014E-01 | 9.713E-02 | 2.8824E-03 | -2.597E-02 |
| 12 | 9.4302 | -2.6481E-02 | -7.2453E-02 | -1.2564E-02 | 1.0518E-01 | -1.3069E-01 | 1.012E-01 | -4.9828E-02 |
| 13 | -6.3974 | -4.0804E-03 | -4.8104E-03 | -2.8876E-02 | 2.7645E-02 | -8.0492E-03 | 4.3498E-04 | 1.7843E-04 |
| 14 | -0.090287 | -8.7822E-02 | -6.8403E-02 | 1.1189E-01 | -7.5062E-02 | 3.1391E-02 | -8.2259E-03 | 1.2945E-03 |
| 15 | -5.1898 | -1.4654E-01 | 8.9915E-02 | -4.4661E-02 | 1.6743E-02 | -4.6029E-03 | 8.8136E-04 | -1.1006E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.2453E-01 | 1.8781E-02 |
| 3 | 2.8215E-01 | -3.4269E-02 |
| 4 | 2.8277E-01 | -3.8654E-02 |
| 5 | -2.019E+00 | 3.8443E-01 |
| 6 | -9.6585E-01 | 1.9182E-01 |
| 7 | -1.4519E-01 | -8.9507E-04 |
| 8 | 3.5499E-01 | -7.3557E-02 |
| 9 | -2.2694E-01 | 3.2198E-02 |
| 10 | 8.7654E-02 | -9.5525E-03 |
| 11 | 1.0773E-02 | -1.4274E-03 |
| 12 | 1.3424E-02 | -1.4675E-03 |
| 13 | -2.712E-05 | 7.2411E-07 |
| 14 | -1.1162E-04 | 4.0551E-06 |
| 15 | 7.9805E-06 | -2.5222E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0168 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.11 | mm | 0.0329 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.61 | mm | 0.133 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.49 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 35.49 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.06 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.39 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
