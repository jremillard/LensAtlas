# Miniature camera lens, 5 elements, 9.13 mm, f/2.7

- lens: US9989741B1/embodiment-6
- source: US9989741B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.13
- f_number: 2.7
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 9.13 mm at f/2.7, with a half field of 17.5 degrees.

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
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.225 | air | stop |
| 2 | 5.03 | 1.778 | 1.545 / 56.1 | element 1, asphere |
| 3 | -5.42 | 0.05 | air | asphere |
| 4 | -4.843 | 1.504 | 1.614 / 26 | element 2, asphere |
| 5 | 100 | 0.092 | air | asphere |
| 6 | 12.67 | 0.887 | 1.566 / 37.4 | element 3, asphere |
| 7 | 10.076 | 0.317 | air | asphere |
| 8 | 2.459 | 1.226 | 1.566 / 37.4 | element 4, asphere |
| 9 | 2.943 | 0.438 | air | asphere |
| 10 | infinity | 0.402 | air |  |
| 11 | -98.901 | 0.778 | 1.566 / 37.4 | element 5, asphere |
| 12 | 6.928 | 1.2 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 1.531 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.507 | -2.749E-03 | -3.5331E-04 | -3.8149E-04 | 1.401E-04 | -3.5549E-05 | 4.7102E-06 | -3.1748E-07 |
| 3 | -0.55486 | 1.7886E-02 | -1.5287E-02 | 2.623E-03 | 1.3022E-03 | -7.403E-04 | 1.4896E-04 | -1.3026E-05 |
| 4 | 1.8197 | 3.377E-02 | -1.7208E-02 | 4.3526E-03 | 3.916E-04 | -4.9713E-04 | 1.2645E-04 | -1.4369E-05 |
| 5 | -90 | 2.8606E-02 | -2.4032E-02 | 1.839E-02 | -7.7716E-03 | 1.7081E-03 | -1.2279E-04 | -7.774E-06 |
| 6 | 43.423 | 1.3474E-02 | -2.2562E-02 | 1.8221E-02 | -7.4607E-03 | 1.4868E-03 | -7.4041E-05 | -1.0299E-05 |
| 7 | -90 | -3.829E-02 | 8.0127E-03 | -1.9774E-03 | 2.7158E-04 | 3.9169E-05 | -3.0343E-05 | 5.9995E-06 |
| 8 | -4.2652 | -1.1875E-02 | 3.4267E-03 | -3.7878E-03 | 1.4471E-03 | -4.1145E-04 | 6.4209E-05 | -3.8667E-06 |
| 9 | -2.0375 | -5.4924E-04 | 2.9939E-03 | -2.2424E-03 | 3.5169E-04 | 5.9942E-05 | -9.6278E-06 | -9.8702E-08 |
| 11 | 90 | -6.8786E-02 | 9.9799E-03 | -4.8282E-04 | -4.7224E-04 | 1.3654E-04 | 7.446E-06 | -1.2277E-06 |
| 12 | 4.4346 | -5.7339E-02 | 1.2332E-02 | -2.1387E-03 | 1.7245E-05 | 9.3501E-05 | -1.9427E-05 | 1.2566E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.13 | mm | 0.0365 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.09 | mm | 0.0407 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.49 | mm | 0.0599 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -99.17 | mm | 0.793 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.8 | mm | 0.11 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.41 | mm | 0.0913 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
