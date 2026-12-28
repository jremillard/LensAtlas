# Miniature camera lens, 5 elements, 2.9 mm, f/2.55

- lens: US8917458B2/embodiment-7
- source: US8917458B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.55
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.9 mm at f/2.55, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 2.01375 | 0.413 | 1.544 / 55.9 | element 1, asphere |
| 3 | -16.2396 | 0.275 | air | asphere |
| 4 | -8.1011 | 0.275 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.2993 | 0.161 | air | asphere |
| 6 | 8.6007 | 0.585 | 1.544 / 55.9 | element 3, asphere |
| 7 | -34.4019 | 0.257 | air | asphere |
| 8 | 3.4733 | 0.384 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.20037 | 0.29 | air | asphere |
| 10 | 6.6361 | 0.33 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.82548 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.329 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -13.2734 | 1.69567E-01 | -3.11427E-01 | 2.9387E-01 | -6.8866E-01 | -9.42319E-02 | -1.65949E-02 |
| 3 | -1 | -1.24375E-01 | -2.45376E-01 | 1.58758E-01 | -7.38048E-01 | -5.79924E-03 | -6.6585E-02 |
| 4 | -1 | -3.60877E-01 | -7.44782E-02 | -2.39893E-01 | -6.55077E-01 | 8.66233E-01 | -2.28404E-01 |
| 5 | -32.3194 | -1.36084E-01 | -1.06581E-01 | 2.33975E-01 | -4.6572E-01 | 3.59673E-01 | -6.89099E-02 |
| 6 | 3 | -1.32001E-01 | -7.46307E-02 | 2.50051E-01 | -3.66382E-01 | 2.67513E-01 | -5.17077E-02 |
| 7 | 3 | -3.65776E-01 | -3.5673E-02 | 1.50946E-01 | -6.86193E-02 | 3.67328E-02 | 6.29146E-04 |
| 8 | -20.1134 | -5.58356E-02 | 3.39925E-02 | -2.18167E-01 | 3.09895E-01 | -1.68266E-01 | 3.14614E-02 |
| 9 | -6.06302 | 9.05334E-02 | 1.17492E-01 | -1.36996E-01 | 6.21067E-02 | -1.72069E-02 | 2.64393E-03 |
| 10 | -1 | -1.96703E-01 | 6.00724E-02 | 3.08348E-02 | -1.70339E-02 | -4.06578E-03 | 2.05999E-03 |
| 11 | -4.13645 | -1.43775E-01 | 6.4429E-02 | -1.93125E-02 | 3.446E-03 | -5.44316E-04 | 4.48724E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.71 | mm | 0.102 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.69 | mm | 0.0135 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.77 | mm | 0.0142 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
