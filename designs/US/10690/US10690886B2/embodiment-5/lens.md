# Miniature camera lens, 7 elements, 4.2 mm, f/1.7

- lens: US10690886B2/embodiment-5
- source: US10690886B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 1.7
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 4.2 mm at f/1.7, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.42 | air | stop |
| 2 | 1.973 | 0.63 | 1.545 / 56 | element 1, asphere |
| 3 | 8.922 | 0.035 | air | asphere |
| 4 | 2.177 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.616 | 0.345 | air | asphere |
| 6 | infinity | 0.125 | air |  |
| 7 | 17.865 | 0.544 | 1.544 / 56 | element 3, asphere |
| 8 | -3.049 | 0.04 | air | asphere |
| 9 | -2.539 | 0.29 | 1.543 / 33.8 | element 4, asphere |
| 10 | 12.317 | 0.058 | air | asphere |
| 11 | 2.922 | 0.31 | 1.66 / 20.4 | element 5, asphere |
| 12 | 3.173 | 0.277 | air | asphere |
| 13 | 67.336 | 0.792 | 1.544 / 56 | element 6, asphere |
| 14 | -1.202 | 0.33 | air | asphere |
| 15 | -4.981 | 0.423 | 1.534 / 55.9 | element 7, asphere |
| 16 | 1.495 | 0.5 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.060608 | 1.0307E-02 | -2.0252E-02 | 5.3692E-02 | -7.0748E-02 | 4.5714E-02 | -1.2055E-02 | 0 |
| 3 | 8.1062 | -9.2112E-02 | 2.2578E-01 | -3.1289E-01 | 2.4831E-01 | -1.0719E-01 | 1.7927E-02 | 0 |
| 4 | 0.049832 | -1.6642E-01 | 2.411E-01 | -3.0202E-01 | 2.5504E-01 | -1.2233E-01 | 2.4104E-02 | 0 |
| 5 | -0.039588 | -9.6538E-02 | 4.4529E-02 | 1.5866E-03 | -1.4148E-02 | 8.1647E-03 | 0 | 0 |
| 7 | 66.347 | -4.679E-02 | 4.599E-03 | -4.9254E-02 | -8.5128E-03 | 1.9225E-02 | 0 | 0 |
| 8 | -3.25 | -9.1551E-02 | -1.2422E-01 | 2.6944E-01 | -2.1428E-01 | 9.2057E-02 | -1.6837E-02 | 0 |
| 9 | -1.2928 | 2.4613E-02 | -2.8917E-01 | 4.5242E-01 | -2.4617E-01 | 5.0594E-02 | -2.0489E-03 | 0 |
| 10 | 61.771 | 7.4971E-03 | -9.432E-02 | 5.9025E-02 | -2.8511E-02 | 6.2064E-03 | -8.6487E-04 | 3.0736E-04 |
| 11 | -32.451 | -5.5258E-02 | -5.0047E-02 | 1.0078E-01 | -1.5425E-01 | 9.8776E-02 | -2.6524E-02 | 2.5454E-03 |
| 12 | -30.034 | -8.5705E-02 | 3.9429E-03 | 3.1757E-02 | -5.374E-02 | 3.3115E-02 | -8.2929E-03 | 7.2937E-04 |
| 13 | -17.456 | -4.6015E-02 | 1.4084E-02 | -4.5809E-02 | 4.7447E-02 | -2.2542E-02 | 5.204E-03 | -4.6557E-04 |
| 14 | -5.1694 | -1.1487E-01 | 1.2657E-01 | -1.2121E-01 | 6.8347E-02 | -1.9847E-02 | 2.8344E-03 | -1.5903E-04 |
| 15 | -1.1787 | -4.4215E-02 | -1.1354E-02 | 1.122E-02 | -2.436E-03 | 2.2533E-04 | -7.8277E-06 | 0 |
| 16 | -8.2631 | -6.0343E-02 | 2.1483E-02 | -6.5713E-03 | 1.3643E-03 | -1.7331E-04 | 1.1813E-05 | -3.2376E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.36 | mm | 0.0909 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.83 | mm | 0.0386 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.85 | mm | 0.0308 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 37.5 | mm | 0.3 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.11 | mm | 0.0169 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
