# Miniature camera lens, 5 elements, 4.833 mm, f/1.4

- lens: US9746643B2/embodiment-2
- source: US9746643B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.833
- f_number: 1.4
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.833 mm at
f/1.4, with a half field of 38 degrees.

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
- Half field: 38.0002 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.034 | air | stop |
| 2 | 3.433247182 | 0.55 | 1.565 / 58 | element 1, asphere |
| 3 | 5.19625766 | 0.576 | air | asphere |
| 4 | -1.512665852 | 0.327 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.605018141 | 0.05 | air | asphere |
| 6 | 2.361695079 | 0.492 | 1.583 / 30.2 | element 3, asphere |
| 7 | 1.454093279 | 0.136 | air | asphere |
| 8 | 2.150390914 | 2.745 | 1.565 / 58 | element 4, asphere |
| 9 | -2.733412015 | 0.608 | air | asphere |
| 10 | -4.265146638 | 0.559 | 1.607 / 26.6 | element 5, asphere |
| 11 | 4.214297713 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 0.869 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -8.629475 | 9.461341E-03 | -4.780743E-03 | -1.439673E-03 | 5.377027E-04 | -4.341801E-05 | -9.547468E-06 |
| 3 | -5.005119 | -3.122262E-02 | 1.76501E-04 | -2.402534E-03 | 1.95785E-04 | 4.286351E-04 | -1.010978E-04 |
| 4 | -1.476027 | 3.750494E-02 | 1.17684E-02 | -8.313273E-03 | 8.188345E-04 | 3.943149E-04 | -9.184088E-05 |
| 5 | -3.647437 | 1.558045E-02 | 1.627703E-02 | -4.55736E-03 | -5.648085E-04 | 2.716994E-04 | -2.225498E-05 |
| 6 | -9.827019 | 2.352323E-02 | -6.67909E-03 | 2.782409E-04 | 1.717272E-04 | -6.625468E-05 | 6.271686E-06 |
| 7 | -5.677896 | -3.050577E-03 | 3.961915E-03 | -1.413547E-03 | -9.044427E-05 | 4.001175E-05 | -2.254974E-06 |
| 8 | -4.408132 | 3.536567E-03 | 1.877852E-03 | -4.159789E-05 | -1.481684E-04 | 2.979371E-05 | -1.619843E-06 |
| 9 | 0.1624895 | 3.209521E-02 | -4.385547E-03 | 9.147872E-04 | 7.376192E-05 | -3.382297E-06 | -1.73086E-06 |
| 10 | 0.5298814 | -1.42126E-02 | -2.113269E-03 | 1.633603E-04 | 1.193678E-04 | -2.14752E-05 | 3.841447E-07 |
| 11 | -14.47627 | -1.450157E-02 | 1.618741E-03 | -5.561153E-05 | -6.4702E-06 | 1.160055E-06 | -5.583501E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8328 | mm | 0.0193 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16.043 | mm | 0.128 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 100 | mm | 0.8 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.068 | mm | 0.0645 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.665 | mm | 0.0213 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.384 | mm | 0.0271 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated 102.429): weak meniscus; table gives 102.43, printed
  100.000, within design rounding.
