# Wide-angle lens, 5 elements, 2.4 mm, f/2.5

- lens: US9435985B2/embodiment-3
- source: US9435985B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 2.5
- half_field_deg: 49.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.4 mm at f/2.5, with a half field of 49.8 degrees.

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
- Half field: 49.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 0.661 | 1.608 / 25.7 | element 1, asphere |
| 2 | -13.427 | 0.568 | air | asphere |
| 3 | infinity | 0.028 | air | stop |
| 4 | 15.87 | 0.552 | 1.542 / 62.9 | element 2, asphere |
| 5 | -1.478 | 0.247 | air | asphere |
| 6 | -1.496 | 0.342 | 1.633 / 23.4 | element 3, asphere |
| 7 | -27.307 | 0.05 | air | asphere |
| 8 | -5.96 | 1.017 | 1.535 / 55.7 | element 4, asphere |
| 9 | -0.77 | 0.131 | air | asphere |
| 10 | 1.838 | 0.503 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.674 | 0.55 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.451 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -66.43 | 3.268E-02 | -9.9201E-03 | 7.6963E-03 | -3.4114E-03 | 8.2781E-04 | -7.0404E-05 | 0 |
| 2 | -90 | 6.7059E-02 | -3.5178E-02 | 4.3924E-02 | -4.0751E-02 | 2.186E-02 | -4.3369E-03 | 0 |
| 4 | 4.4528 | -2.1017E-01 | 1.7761E+00 | -2.2145E+01 | 1.0047E+02 | -1.7428E+02 | 0 | 0 |
| 5 | 3.1822 | -1.5238E-01 | -5.3686E-01 | 2.2128E+00 | -3.7092E+00 | 2.8901E+00 | 0 | 0 |
| 6 | -0.8902 | -5.8746E-01 | -4.2931E-01 | 2.2373E+00 | -1.6856E+00 | 4.9325E-02 | 0 | 0 |
| 7 | 59.808 | -2.1952E-01 | -3.1841E-01 | 1.0182E+00 | -9.1777E-01 | 2.7561E-01 | 0 | 0 |
| 8 | 26.236 | 6.6256E-02 | -5.0462E-01 | 1.1342E+00 | -1.393E+00 | 1.0968E+00 | -5.4549E-01 | 1.2765E-01 |
| 9 | -1.8376 | -7.321E-02 | 3.9319E-02 | 9.4781E-03 | -4.5693E-02 | 4.352E-02 | -1.1E-02 | 0 |
| 10 | -24.652 | -2.6662E-02 | -4.5712E-02 | 3.5161E-02 | -1.2052E-02 | 2.286E-03 | -2.2714E-04 | 9.1382E-06 |
| 11 | -3.7034 | -8.0456E-02 | 2.8672E-02 | -8.195E-03 | 1.2779E-03 | -7.29E-05 | -4.0978E-06 | 4.9722E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 19.51 | mm | 0.156 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.51 | mm | 0.0201 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
