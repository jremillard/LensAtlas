# Miniature camera lens, 3 elements, 4.77 mm, f/2.5

- lens: US10031317B2/embodiment-11
- source: US10031317B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.77
- f_number: 2.5
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 4.77 mm at
f/2.5, with a half field of 22.2 degrees.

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
- Half field: 22.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.718 | 0.745 | 1.583 / 55 | element 1, asphere |
| 2 | -5.727 | 0.04 | air | asphere |
| 3 | infinity | 0.049 | air | stop |
| 4 | -8.074 | 1.051 | 1.614 / 25.6 | element 2, asphere |
| 5 | 2.64 | 0.939 | air | asphere |
| 6 | -12.018 | 1.3 | 1.64 / 23.3 | element 3, asphere |
| 7 | 28.152 | 0.316 | air | asphere |
| 8 | infinity | 0.35 | 1.517 / 64.2 |  |
| 9 | infinity | 0.294 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.99182 | 1.1161E-02 | 1.4481E-02 | -3.5796E-02 | 3.1107E-02 | -1.5102E-02 | 0 |
| 2 | -1 | 1.6958E-02 | 3.4567E-03 | -2.948E-02 | 1.6853E-02 | -5.1448E-03 | 0 |
| 4 | -35.109 | 1.8094E-02 | 1.6889E-02 | -2.1314E-02 | -9.1958E-04 | 1.3445E-02 | 0 |
| 5 | -87.354 | 5.585E-01 | -1.898E+00 | 5.5586E+00 | -9.8481E+00 | 9.4766E+00 | -3.6977E+00 |
| 6 | -55.959 | -6.934E-02 | -8.7244E-02 | 1.3929E-01 | -1.3841E-01 | 4.0025E-02 | 5.9606E-03 |
| 7 | -90 | -2.8689E-02 | -3.1955E-02 | 2.411E-02 | -1.0521E-02 | 2.1689E-03 | -1.578E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.77 | mm | 0.0191 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.12 | mm | 0.025 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13 | mm | 0.104 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
