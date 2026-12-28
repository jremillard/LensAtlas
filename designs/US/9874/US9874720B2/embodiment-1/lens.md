# Miniature camera lens, 5 elements, 4.26 mm, f/2.12

- lens: US9874720B2/embodiment-1
- source: US9874720B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 2.12
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.26 mm at f/2.12, with a half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.393 | air | stop |
| 2 | 1.434 | 0.629 | 1.535 / 55.7 | element 1, asphere |
| 3 | 11.535 | 0.052 | air | asphere |
| 4 | 16.839 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.549 | 0.379 | air | asphere |
| 6 | -22.317 | 0.407 | 1.614 / 25.6 | element 3, asphere |
| 7 | -37.683 | 0.459 | air | asphere |
| 8 | 3.714 | 0.344 | 1.583 / 30.2 | element 4, asphere |
| 9 | 3.756 | 0.403 | air | asphere |
| 10 | 2.71 | 0.821 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.798 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.355 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.9057 | 1.48E-01 | 3.1631E-02 | -2.1381E-01 | 3.0089E-01 | -1.4879E-01 | -5.6929E-05 | -6.3564E-05 |
| 3 | 81.126 | -2.01E-01 | 4.007E-01 | -3.2339E-01 | 6.1536E-02 | -1.1828E-03 | 1.432E-03 | -3.9417E-04 |
| 4 | -67.7 | -2.5701E-01 | 7.1822E-01 | -8.1482E-01 | 5.9678E-01 | -4.0758E-01 | 2.5424E-01 | -6.9494E-02 |
| 5 | -27.476 | -3.7903E-02 | 4.4152E-01 | -1.1901E+00 | 3.2337E+00 | -5.609E+00 | 5.1544E+00 | -1.8174E+00 |
| 6 | 84.244 | -1.7204E-01 | 3.0087E-02 | -5.1244E-02 | 4.0113E-01 | -9.7297E-01 | 1.074E+00 | -4.0524E-01 |
| 7 | -90 | -1.4988E-01 | -3.482E-03 | 1.3167E-01 | -1.9575E-01 | 1.8094E-01 | -7.5692E-02 | 1.8109E-02 |
| 8 | -73.247 | 4.5048E-02 | -2.2075E-01 | 2.5995E-01 | -2.68E-01 | 1.7767E-01 | -6.6427E-02 | 1.0581E-02 |
| 9 | -71.121 | -2.7074E-02 | -8.4917E-03 | -1.9701E-02 | 1.8416E-02 | -6.4598E-03 | 1.1475E-03 | -9.7581E-05 |
| 10 | -19.266 | -1.5012E-01 | 3.2235E-02 | 5.6233E-03 | -2.806E-03 | 2.9319E-04 | 5.1258E-06 | -1.7248E-06 |
| 11 | -6.5499 | -8.1795E-02 | 2.9107E-02 | -1.1326E-02 | 3.3138E-03 | -6.1702E-04 | 6.2622E-05 | -2.5742E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -90.02 | mm | 0.72 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 141.8 | mm | 1.13 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.65 | mm | 0.117 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
