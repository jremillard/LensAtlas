# Miniature camera lens, 4 elements, 3.88 mm, f/2.8

- lens: US8411377B2/table-7
- source: US8411377B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.8
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
photographing". It has 4 elements and 8 aspheric surfaces. The focal length is 3.88 mm at f/2.8,
with a half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.069 | air | stop |
| 2 | 2.07727 | 0.536 | 1.53 / 55.8 | element 1, asphere |
| 3 | 3.1215 | 0.07 | air | asphere |
| 4 | 1.83985 | 0.306 | 1.583 / 30.2 | element 2, asphere |
| 5 | 1.99005 | 0.744 | air | asphere |
| 6 | -3.3643 | 0.884 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.21628 | 0.07 | air | asphere |
| 8 | 1.50272 | 0.442 | 1.632 / 23.4 | element 4, asphere |
| 9 | 0.88496 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.761 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.763901 | -7.86249E-03 | 5.17383E-02 | 3.96034E-02 | -5.63269E-01 | 7.02222E-01 | 3.32559E-01 | -7.53066E-01 |
| 3 | -1 | -5.752E-01 | 5.5376E-01 | -1.62143E-01 | -3.81951E-01 | 3.36404E-01 | 2.83737E-02 | 1.59856E-02 |
| 4 | -1 | -6.67041E-01 | 1.45E-01 | 6.02319E-01 | -2.37638E-01 | -5.43744E-01 | -1.5114E-02 | 5.55549E-01 |
| 5 | -1 | -2.01777E-01 | -9.6732E-02 | 4.23752E-01 | -2.12923E-01 | 4.80684E-02 | -2.80765E-01 | 2.22999E-01 |
| 6 | -94.5002 | -1.3428E-01 | 2.30272E-01 | -3.70974E-01 | 2.29468E-01 | -5.2518E-02 | -5.29847E-03 | 5.52092E-03 |
| 7 | -0.745129 | 5.08555E-02 | 3.52858E-02 | -1.42033E-01 | 9.33514E-02 | -2.20398E-03 | -2.64568E-02 | 9.17299E-03 |
| 8 | -9.81161 | -9.76516E-02 | -2.4724E-02 | 6.79471E-03 | 1.02316E-03 | -2.41116E-04 | 9.92566E-05 | -9.87739E-06 |
| 9 | -4.16425 | -1.18992E-01 | 3.17387E-02 | -7.69309E-03 | 1.09203E-03 | 1.60595E-05 | -3.48461E-05 | 4.83239E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.95 | mm | 0.0796 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 23.87 | mm | 0.191 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.15 | mm | 0.0252 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.71 | mm | 0.0377 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
