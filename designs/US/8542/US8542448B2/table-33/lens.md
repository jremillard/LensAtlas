# Miniature camera lens, 5 elements, 3.63 mm, f/2.2

- lens: US8542448B2/table-33
- source: US8542448B2
- example: Table 33, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 2.2
- half_field_deg: 37.383
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens, imaging apparatus and
portable terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.63 mm
at f/2.2.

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
- Half field: 37.383 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop |
| 2 | 2.2898 | 0.5711 | 1.53339 / 55.9 | element 1, asphere |
| 3 | -7.6537 | 0.1 | air | asphere |
| 4 | 5.5006 | 0.4 | 1.63351 / 23.6 | element 2, asphere |
| 5 | 1.9134 | 0.3702 | air | asphere |
| 6 | 4.1964 | 0.5971 | 1.53339 / 55.9 | element 3, asphere |
| 7 | 7.0536 | 0.4539 | air | asphere |
| 8 | 11.942 | 0.713 | 1.53339 / 55.9 | element 4, asphere |
| 9 | -0.9331 | 0.1 | air | asphere |
| 10 | -100.5627 | 0.4 | 1.53339 / 55.9 | element 5, asphere |
| 11 | 0.7982 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.3748 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.0147359 | -2.2798893E-02 | 1.4768487E-01 | -7.1772744E-01 | 9.6819267E-01 | 4.6878645E-01 | -3.0149166E+00 | 3.2361401E+00 |
| 3 | 0 | 3.6252967E-02 | -4.5270318E-01 | 1.1423778E+00 | -1.9281776E+00 | 2.6201081E+00 | -2.7800577E+00 | 1.7224149E+00 |
| 4 | 0 | 4.3760477E-02 | -5.3118961E-01 | 1.1929172E+00 | -2.0697569E+00 | 3.610116E+00 | -4.4579922E+00 | 2.8888274E+00 |
| 5 | 0.2772714 | 4.4895969E-02 | -4.2848844E-01 | 6.6412287E-01 | -6.3281281E-01 | 7.4847896E-01 | -8.4648689E-01 | 5.0028969E-01 |
| 6 | -4.1928155 | -1.7819259E-02 | 1.4872921E-02 | -4.1443682E-01 | 4.6976883E-01 | 4.292097E-01 | -1.2736308E+00 | 9.8850186E-01 |
| 7 | -235.14629 | -4.7734029E-02 | 2.1868179E-01 | -5.9202923E-01 | 3.5327985E-01 | 3.0953154E-01 | -5.5565194E-01 | 2.8022312E-01 |
| 8 | 25.145033 | -1.0042372E-01 | 3.6076073E-01 | -6.8867494E-01 | 3.8316439E-01 | 9.5449287E-02 | -2.6309408E-01 | 1.5656682E-01 |
| 9 | -9.0479536 | -3.3501337E-01 | 2.8261077E-01 | -3.6380557E-02 | -1.1321755E-01 | -1.1205081E-02 | 7.4265063E-02 | -1.7125198E-02 |
| 10 | 30.219121 | -1.4922776E-01 | -8.1362898E-02 | 1.0384088E-01 | -2.0176707E-02 | 1.1123319E-02 | -1.1406522E-02 | 3.7622483E-03 |
| 11 | -7.4666569 | 9.6707826E-02 | -3.2653742E-01 | 2.6505296E-01 | -4.7136718E-02 | -6.4542042E-02 | 4.6082328E-02 | -1.2127605E-02 |

| surface | A10 |
|---|---|
| 2 | -1.1871206E+00 |
| 3 | -4.4966791E-01 |
| 4 | -7.2255891E-01 |
| 5 | -1.0912531E-01 |
| 6 | -2.6761898E-01 |
| 7 | -4.7558694E-02 |
| 8 | -3.8914161E-02 |
| 9 | -2.6288498E-03 |
| 10 | -4.04671E-04 |
| 11 | 1.1785153E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
