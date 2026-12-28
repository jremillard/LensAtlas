# Miniature camera lens, 7 elements, 5.8 mm, f/1.91

- lens: US10935760B2/embodiment-11
- source: US10935760B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: 1.91
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 5.8 mm at f/1.91, with a half field of 33.9 degrees.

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
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.728 | air | stop |
| 2 | 1.889 | 0.945 | 1.545 / 56.1 | element 1, asphere |
| 3 | 162.353 | 0.126 | air | asphere |
| 4 | -12.721 | 0.3 | 1.65 / 21.5 | element 2, asphere |
| 5 | 84.597 | 0.16 | air | asphere |
| 6 | -24.956 | 0.26 | 1.634 / 23.8 | element 3, asphere |
| 7 | 6.47 | 0.146 | air | asphere |
| 8 | infinity | 0.104 | air |  |
| 9 | 9.485 | 0.367 | 1.614 / 26 | element 4, asphere |
| 10 | 9.555 | 0.186 | air | asphere |
| 11 | 9.678 | 0.277 | 1.614 / 26 | element 5, asphere |
| 12 | 37.085 | 0.657 | air | asphere |
| 13 | 126.966 | 1.28 | 1.566 / 37.4 | element 6, asphere |
| 14 | 71.87 | 0.619 | air | asphere |
| 15 | 35.697 | 0.305 | 1.534 / 55.9 | element 7, asphere |
| 16 | 3.213 | 0.3 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.203 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.32631 | 5.7853E-03 | -2.2777E-04 | 7.4122E-03 | -8.694E-03 | 4.6917E-03 | -9.8916E-04 | 0 |
| 3 | 81.291 | -1.5725E-03 | 9.2872E-03 | -5.6263E-03 | 1.3218E-03 | -1.6604E-04 | 0 | 0 |
| 4 | 63.443 | 2.8327E-03 | 3.9149E-02 | -3.6829E-02 | 2.561E-02 | -1.0192E-02 | 2.0236E-03 | 0 |
| 5 | 64.475 | -1.0876E-02 | 3.3327E-02 | -1.7502E-02 | 4.7812E-03 | 0 | 0 | 0 |
| 6 | 90 | -1.9154E-02 | 2.0865E-02 | -1.5251E-02 | 4.0325E-03 | 0 | 0 | 0 |
| 7 | -69.939 | 3.776E-02 | -6.4812E-03 | -6.7069E-03 | 2.266E-02 | -2.2834E-02 | 8.6777E-03 | 0 |
| 9 | 49.175 | -8.2156E-02 | 4.7407E-02 | -1.0124E-01 | 8.8388E-02 | -5.1805E-02 | 1.1353E-02 | 0 |
| 10 | 31.348 | -1.2091E-01 | 6.2355E-02 | -8.3052E-02 | 5.6095E-02 | -2.5648E-02 | 5.8E-03 | 0 |
| 11 | -90 | -9.4177E-02 | 2.676E-02 | 2.0413E-02 | -3.0516E-02 | 1.4324E-02 | -2.516E-03 | 0 |
| 12 | -0.000000000000036425 | -5.7983E-02 | 1.0237E-02 | 3.4518E-02 | -2.5947E-02 | 7.96E-03 | -1.1705E-03 | 6.745E-05 |
| 13 | 48.609 | -4.3669E-02 | 6.9923E-03 | -8.1727E-03 | 7.9093E-03 | -3.8542E-03 | 1.0577E-03 | -1.6406E-04 |
| 14 | -20.65 | -1.9943E-02 | -4.8507E-03 | 4.6158E-03 | -2.2299E-03 | 6.8427E-04 | -1.2935E-04 | 1.4432E-05 |
| 15 | 90 | -1.3329E-01 | 6.3054E-02 | -2.0704E-02 | 4.8797E-03 | -7.6995E-04 | 7.7623E-05 | -4.7733E-06 |
| 16 | -21.074 | -7.6201E-02 | 2.8517E-02 | -6.8439E-03 | 1.0811E-03 | -1.149E-04 | 8.5075E-06 | -4.4998E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 1.3322E-05 | -4.387E-07 |
| 14 | -8.8042E-07 | 2.2972E-08 |
| 15 | 1.6303E-07 | -2.3731E-09 |
| 16 | 1.578E-08 | -2.6633E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.5 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.98 | mm | 0.136 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.08 | mm | 0.0646 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 707.75 | mm | 5.66 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 21.26 | mm | 0.17 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -295.07 | mm | 2.36 | printed | TABLE-US-00030 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.64 | mm | 0.0531 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
