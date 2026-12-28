# Miniature camera lens, 6 elements, 4.45 mm, f/2.4

- lens: US9939614B2/example-2
- source: US9939614B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 2.4
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens for forming an image on
an imaging element". It has 6 elements and 12 aspheric surfaces. The focal length is 4.45 mm at
f/2.4, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.984 | 0.813 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.544 | 0.25 | air | stop, asphere |
| 3 | 4.699 | 0.601 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -2.84 | 0.05 | air | asphere |
| 5 | -11.048 | 0.424 | 1.6355 / 23.9 | element 3, asphere |
| 6 | 5.683 | 0.453 | air | asphere |
| 7 | -1.587 | 0.39 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.781 | 0.049 | air | asphere |
| 9 | 2.374 | 0.283 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 1.938 | 0.222 | air | asphere |
| 11 | 2.837 | 1.371 | 1.6142 / 26 | element 6, asphere |
| 12 | 2.773 | 0.25 | air | asphere |
| 13 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.656 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.562E-03 | -5.283E-03 | -6.019E-03 | 1.512E-02 | -2.132E-02 | 1.176E-02 | -2.562E-03 |
| 2 | 0 | 7.151E-03 | -2.59E-02 | -1.896E-03 | 7.062E-03 | -2.034E-02 | -6.137E-02 | 7.709E-02 |
| 3 | 0 | -6.912E-03 | 7.562E-02 | -3.139E-01 | 4.38E-01 | -2.477E-01 | -4.975E-02 | 5.729E-02 |
| 4 | 0 | 2.189E-02 | -1.271E-01 | 9.746E-02 | -7.408E-02 | 4.872E-02 | -8.073E-04 | -2.966E-02 |
| 5 | 0 | -3.905E-02 | -1.496E-01 | 1.412E-01 | -8.861E-02 | -3.623E-02 | 1.304E-01 | -8.493E-02 |
| 6 | 0 | -5.584E-02 | -3.533E-03 | -1.964E-02 | 1.995E-02 | -4.134E-03 | -5.348E-03 | 2.536E-03 |
| 7 | 0 | 6.106E-02 | -1.07E-02 | 1.031E-02 | 9.566E-03 | -5.906E-04 | -1.078E-04 | -3.008E-04 |
| 8 | 0 | -2.294E-02 | 9.575E-03 | 7.558E-03 | 4.687E-03 | 1.223E-03 | -1.305E-04 | -3.746E-04 |
| 9 | 0 | -6.166E-02 | -2.713E-02 | 1.008E-02 | -2.386E-04 | -6.953E-04 | -6.361E-05 | 4.752E-05 |
| 10 | 0 | -8.046E-02 | -8.611E-03 | 4.902E-03 | -1.101E-03 | -5.329E-05 | -3.142E-05 | 3.517E-06 |
| 11 | 0 | -1.145E-01 | 3.473E-02 | -4.742E-03 | -4.263E-04 | -4.328E-05 | 4.462E-05 | -5.887E-06 |
| 12 | 0 | -6.424E-02 | 9.466E-03 | -1.069E-03 | -1.307E-05 | 9.654E-06 | 2.331E-07 | -1.228E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
