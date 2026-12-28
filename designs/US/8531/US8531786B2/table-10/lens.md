# Miniature camera lens, 5 elements, 3 mm, f/2.45

- lens: US8531786B2/table-10
- source: US8531786B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.45
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical system for imaging pickup".
It has 5 elements and 10 aspheric surfaces. The focal length is 3 mm at f/2.45, with a half field of
36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.7408 | 0.843 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.5293 | -0.088 | air | asphere |
| 3 | infinity | 0.126 | air | stop |
| 4 | 4.2277 | 0.256 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.63187 | 0.501 | air | asphere |
| 6 | -27.7778 | 0.294 | 1.65 / 21.4 | element 3, asphere |
| 7 | 9.5461 | 0.132 | air | asphere |
| 8 | -4.7939 | 0.807 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.71604 | 0.183 | air | asphere |
| 10 | -46.938 | 0.398 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.77855 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.338 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -143.485 | 7.02403E-02 | -2.56188E-01 | 2.39831E-01 | -1.51837E-01 | 4.86385E-02 | -2.53323E-02 |
| 2 | -12.4769 | -1.04406E-01 | -9.41948E-02 | 2.5036E-01 | -1.91942E-01 | -8.08693E-02 | 9.9892E-03 |
| 4 | -8.57062 | 4.17329E-03 | -8.72953E-02 | 2.54476E-01 | -6.74209E-01 | 8.272E-01 | -3.88301E-01 |
| 5 | -14.5624 | -2.89393E-02 | 9.5591E-03 | -8.37638E-02 | -2.43424E-01 | 3.71523E-01 | -1.46767E-01 |
| 6 | -1 | -3.02041E-01 | -1.46985E-01 | 4.30998E-01 | -3.56085E-01 | 1.69578E-01 | -7.81456E-05 |
| 7 | -1 | -1.94948E-01 | -6.25439E-02 | 1.49949E-01 | -6.07251E-02 | 4.35824E-02 | -8.37219E-03 |
| 8 | 12.6186 | 5.85946E-02 | 6.25502E-02 | -2.17264E-01 | 3.00952E-01 | -1.73183E-01 | 3.69773E-02 |
| 9 | -3.4091 | -1.53074E-01 | 1.80218E-01 | -1.15799E-01 | 6.74532E-02 | -1.75116E-02 | 1.83301E-04 |
| 10 | -1 | -4.82332E-02 | -6.3024E-02 | 4.2571E-02 | -5.26664E-03 | -2.04721E-03 | 3.86326E-04 |
| 11 | -5.79898 | -8.26518E-02 | 2.70388E-02 | -9.74785E-03 | 2.57173E-03 | -4.43064E-04 | 2.97028E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.23 | mm | 0.0178 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.9 | mm | 0.0872 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.45 | mm | 0.0116 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.44 | mm | 0.0115 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
