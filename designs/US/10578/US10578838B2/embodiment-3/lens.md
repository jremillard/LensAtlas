# Miniature camera lens, 5 elements, 5.09 mm, f/2.68

- lens: US10578838B2/embodiment-3
- source: US10578838B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.09
- f_number: 2.68
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.09 mm at f/2.68, with a half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.412 | air | stop |
| 2 | 1.299 | 0.595 | 1.545 / 56 | element 1, asphere |
| 3 | 10.909 | 0.131 | air | asphere |
| 4 | -4.422 | 0.24 | 1.66 / 20.4 | element 2, asphere |
| 5 | 7.158 | 0.251 | air | asphere |
| 6 | infinity | 0.05 | air |  |
| 7 | 4.145 | 0.346 | 1.66 / 20.4 | element 3, asphere |
| 8 | 8.155 | 0.345 | air | asphere |
| 9 | -4.735 | 0.32 | 1.566 / 37.4 | element 4, asphere |
| 10 | -5.018 | 1.16 | air | asphere |
| 11 | -2.838 | 0.507 | 1.544 / 56 | element 5, asphere |
| 12 | 48.293 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.24888 | -1.7854E-03 | 9.0477E-02 | -1.8162E-01 | 2.0064E-01 | -7.5083E-02 | 0 | 0 |
| 3 | 67.717 | -5.8842E-02 | 3.5532E-01 | -9.7731E-01 | 1.5763E+00 | -1.1369E+00 | 2.3577E-01 | 0 |
| 4 | -85.763 | -8.2806E-02 | 7.6643E-01 | -1.9153E+00 | 2.9706E+00 | -2.3229E+00 | 6.365E-01 | 0 |
| 5 | 17.901 | 1.3743E-03 | 7.0075E-01 | -1.8074E+00 | 3.1985E+00 | -2.6267E+00 | 8.5388E-01 | 0 |
| 7 | 0 | -2.5888E-01 | 1.2362E-01 | 2.1073E-01 | -6.5245E-01 | 1.1603E+00 | -6.0458E-01 | 0 |
| 8 | 0 | -2.7214E-01 | 1.0374E-01 | -1.211E-01 | 4.4277E-01 | -5.3289E-01 | 3.3065E-01 | 0 |
| 9 | 0 | -8.8031E-02 | -2.8234E-01 | 8.1445E-01 | -1.5552E+00 | 1.9108E+00 | -1.3262E+00 | 3.7491E-01 |
| 10 | -33.028 | 6.6568E-03 | -5.4051E-02 | 1.796E-01 | -1.8471E-01 | 8.2081E-02 | -1.5602E-02 | 7.4938E-04 |
| 11 | -18.005 | -1.4825E-01 | 9.7568E-02 | -4.1355E-02 | 1.2748E-02 | -2.5464E-03 | 2.8555E-04 | -1.3449E-05 |
| 12 | 25.672 | -1.3683E-01 | 8.7379E-02 | -4.1123E-02 | 1.2336E-02 | -2.3345E-03 | 2.5005E-04 | -1.1151E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.09 | mm | 0.0204 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.11 | mm | 0.0329 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.35 | mm | 0.0988 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -249.96 | mm | 2 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.91 | mm | 0.0393 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
