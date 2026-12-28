# Miniature camera lens, 4 elements, 3.65 mm, f/2.23

- lens: US8508648B2/example-1
- source: US8508648B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.65
- f_number: 2.23
- half_field_deg: 39.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.65 mm at f/2.23, with a half field of 39.28 degrees.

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
- Half field: 39.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.999 | 0.66 | 1.5247 / 56.2 | element 1, asphere |
| 3 | 27.793 | 0.2 | air | asphere |
| 4 | 9.264 | 0.3 | 1.6142 / 26 | element 2, asphere |
| 5 | 3.154 | 0.56 | air | asphere |
| 6 | -1.281 | 0.42 | 1.5434 / 56 | element 3, asphere |
| 7 | -1.055 | 0.26 | air | asphere |
| 8 | 1.091 | 0.525 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 0.893 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 11 | infinity | 1.0701 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.4294173 | 2.684306E-02 | -1.530709E-01 | 2.60243E-01 | -2.448736E-01 | 0 | 0 | 0 |
| 3 | 0 | -6.080442E-02 | -4.573234E-01 | 5.368732E-01 | -2.824423E-01 | 0 | 0 | 0 |
| 4 | 0 | -9.711859E-02 | -8.900873E-01 | 9.32595E-01 | -2.514303E-01 | 0 | 0 | 0 |
| 5 | 7.044876 | 8.517387E-03 | -6.211149E-01 | 8.568767E-01 | -6.14247E-01 | 1.694307E-01 | -4.588471E-03 | 0 |
| 6 | -2.468875 | 9.20935E-02 | -9.063033E-02 | -4.852762E-02 | 5.447794E-02 | 2.64694E-01 | -4.069938E-01 | 1.595617E-01 |
| 7 | -0.5012411 | -2.467622E-01 | 8.211085E-01 | -1.150718E+00 | 8.110085E-01 | -1.142619E-01 | -9.475051E-02 | 2.929543E-02 |
| 8 | -10.45995 | -1.586746E-01 | 1.054576E-01 | -5.552878E-02 | 1.916989E-02 | -3.709117E-03 | 2.972517E-04 | 0 |
| 9 | -5.570027 | -1.470119E-01 | 8.479959E-02 | -4.342697E-02 | 1.508362E-02 | -3.432991E-03 | 4.622828E-04 | -2.861244E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
