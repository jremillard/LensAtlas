# Miniature camera lens, 3 elements, 5.07 mm, f/2.55

- lens: US10031317B2/embodiment-10
- source: US10031317B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.07
- f_number: 2.55
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 5.07 mm at
f/2.55, with a half field of 21.1 degrees.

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
- Half field: 21.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.372 | air | stop |
| 2 | 1.487 | 0.619 | 1.571 / 52.9 | element 1, asphere |
| 3 | -9.181 | 0.094 | air | asphere |
| 4 | -8.004 | 1.037 | 1.614 / 25.6 | element 2, asphere |
| 5 | 2.593 | 0.725 | air | asphere |
| 6 | -3.544 | 1.3 | 1.614 / 25.6 | element 3, asphere |
| 7 | -6.392 | 0.35 | air | asphere |
| 8 | infinity | 0.33 | 1.517 / 64.2 |  |
| 9 | infinity | 0.703 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.73563 | 2.0445E-02 | 2.4312E-02 | -3.5708E-02 | 3.1671E-02 | -1.013E-02 | 0 |
| 3 | -1 | 1.5704E-03 | -2.2178E-03 | -4.8991E-03 | 1.9608E-02 | -9.8385E-03 | 0 |
| 4 | 17.955 | 8.6684E-04 | 4.8988E-03 | 4.2656E-03 | 1.3008E-02 | -8.7395E-03 | 0 |
| 5 | -90 | 5.9505E-01 | -2.0156E+00 | 5.8199E+00 | -9.8298E+00 | 9.0228E+00 | -3.1899E+00 |
| 6 | 7.2023 | -8.732E-02 | -7.9348E-02 | 1.5107E-01 | -2.0901E-01 | 1.9939E-02 | 1.0485E-01 |
| 7 | 5.8818 | -3.202E-02 | -2.5416E-02 | 3.1734E-02 | -2.0674E-02 | 6.4297E-03 | -7.6245E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.07 | mm | 0.0203 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.29 | mm | 0.0183 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.07 | mm | 0.0246 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.68 | mm | 0.125 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
