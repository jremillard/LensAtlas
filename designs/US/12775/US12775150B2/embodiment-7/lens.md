# Wide-angle lens, 6 elements, 1.95 mm, f/2.38

- lens: US12775150B2/embodiment-7
- source: US12775150B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.95
- f_number: 2.38
- half_field_deg: 71.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces.
The focal length is 1.95 mm at f/2.38, with a half field of 71.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.1571 | 0.6 | 1.729 / 54.7 | element 1 |
| 2 | 2.0008 | 1.111 | air |  |
| 3 | -2.6162 | 0.854 | 1.544 / 56 | element 2, asphere |
| 4 | -1.5576 | 0.03 | air | asphere |
| 5 | 2.1668 | 0.54 | 1.669 / 19.5 | element 3, asphere |
| 6 | 1.5437 | 0.183 | air | asphere |
| 7 | infinity | -0.051 | air | stop |
| 8 | 2.5546 | 0.881 | 1.544 / 56 | element 4, asphere |
| 9 | -1.2131 | 0.03 | air | asphere |
| 10 | 6.1211 | 0.35 | 1.669 / 19.5 | element 5, asphere |
| 11 | 1.8157 | 0.243 | air | asphere |
| 12 | infinity | 0.428 | air |  |
| 13 | 4.166 | 0.693 | 1.544 / 56 | element 6, asphere |
| 14 | 2.5239 | 0.4 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.399 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.45268 | -3.53447E-02 | 6.3296E-02 | -4.08319E-02 | 1.38406E-02 | -1.97424E-03 | 8.354E-06 | 0 |
| 4 | -8.12339 | 2.7995E-02 | -1.6581E-02 | 5.51718E-02 | -6.52144E-02 | 3.58518E-02 | -6.51584E-03 | 0 |
| 5 | -8.31626 | 1.12813E-01 | -1.90344E-01 | 2.66946E-01 | -5.69039E-01 | 6.30614E-01 | -2.254E-01 | 0 |
| 6 | -6.65981 | -1.97094E-01 | 1.13874E+00 | -5.60338E+00 | 1.82603E+01 | -3.18019E+01 | 2.41624E+01 | 0 |
| 8 | 0.104347 | -6.93463E-02 | 1.66301E-01 | 2.24555E-01 | -3.16419E+00 | 7.44997E+00 | -4.97928E+00 | 0 |
| 9 | -0.574728 | -1.90933E-01 | 1.51841E+00 | -6.26931E+00 | 1.29519E+01 | -1.40957E+01 | 6.39709E+00 | 0 |
| 10 | 23.3939 | -5.91763E-01 | 2.44226E+00 | -1.03237E+01 | 2.57384E+01 | -3.92556E+01 | 3.26502E+01 | -1.11747E+01 |
| 11 | -17.976 | -4.59761E-02 | 1.30835E-01 | -3.18475E-01 | 3.83345E-01 | -2.49813E-01 | 1.16658E-01 | -3.26256E-02 |
| 13 | 2.26634 | -2.69798E-01 | 3.08532E-01 | -3.74741E-01 | 3.69682E-01 | -2.42594E-01 | 1.00769E-01 | -2.55314E-02 |
| 14 | 0.225504 | -2.29118E-01 | 1.62502E-01 | -1.26117E-01 | 7.62139E-02 | -3.32265E-02 | 1.0144E-02 | -2.0569E-03 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 13 | 3.60922E-03 | -2.18835E-04 |
| 14 | 2.45059E-04 | -1.27733E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.95 | mm | 0.0078 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.53 | mm | 0.0282 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.51 | mm | 0.0441 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.29 | mm | 0.0983 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.83 | mm | 0.111 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
