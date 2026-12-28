# Miniature camera lens, 3 elements, 3.67 mm, f/2.43

- lens: US10031317B2/embodiment-4
- source: US10031317B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.43
- half_field_deg: 20.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 3.67 mm at
f/2.43, with a half field of 20.3 degrees.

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
- Half field: 20.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop |
| 2 | 1.144 | 0.476 | 1.544 / 55.9 | element 1, asphere |
| 3 | -5.629 | 0.08 | air | asphere |
| 4 | -10.909 | 0.891 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.53 | 0.73 | air | asphere |
| 6 | -8.722 | 0.694 | 1.639 / 23.5 | element 3, asphere |
| 7 | -19.481 | 0 | air | asphere |
| 8 | infinity | 0.2 | air |  |
| 9 | infinity | 0.21 | 1.517 / 64.2 |  |
| 10 | infinity | 0.445 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.0377 | 3.3692E-02 | 3.1509E-01 | -9.946E-01 | 1.7197E+00 | -9.879E-01 | 0 |
| 3 | -53.155 | 1.0478E-01 | 3.8199E-02 | -1.9832E-01 | 8.2316E-01 | -1.0114E+00 | 0 |
| 4 | 90 | 1.3918E-01 | 9.623E-02 | -4.1739E-01 | 8.2958E-01 | -1.0153E+00 | 0 |
| 5 | -74.101 | 2.5404E+00 | -2.147E+01 | 1.4803E+02 | -5.9528E+02 | 1.2666E+03 | -1.0836E+03 |
| 6 | 9.3183 | 9.6762E-03 | -1.0889E+00 | 3.8971E+00 | -7.6961E+00 | 8.4045E+00 | -3.6295E+00 |
| 7 | 65.346 | 4.6102E-02 | -6.7214E-01 | 1.4048E+00 | -1.6242E+00 | 9.6282E-01 | -2.2096E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.04 | mm | 0.0163 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.35 | mm | 0.203 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
