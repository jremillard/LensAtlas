# Miniature camera lens, 5 elements, 3.51 mm, f/2.5

- lens: US9310587B2/embodiment-6
- source: US9310587B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 2.5
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.51 mm at f/2.5, with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | -351.825 | 0.519 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.44 | 0.102 | air | asphere |
| 4 | -35.286 | 0.222 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.382 | 0.346 | air | asphere |
| 6 | 3.24 | 0.651 | 1.544 / 55.9 | element 3, asphere |
| 7 | 82.645 | 0.455 | air | asphere |
| 8 | -0.737 | 0.25 | 1.614 / 25.6 | element 4, asphere |
| 9 | -1.005 | 0.148 | air | asphere |
| 10 | 1.322 | 1.091 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.574 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.356 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -1.2468E-01 | -9.0206E-03 | -1.5778E-01 | 1.8342E-01 | -2.4943E-02 | -7.2963E-02 | -1.7997E-01 |
| 3 | -11.246 | -1.4243E-01 | -4.7565E-02 | 4.0396E-02 | -6.485E-02 | -3.0737E-01 | 8.6609E-01 | -5.784E-01 |
| 4 | 20 | 2.5951E-01 | -6.5383E-01 | 9.9627E-01 | -1.2661E+00 | 1.1034E+00 | -5.1044E-01 | 8.3011E-02 |
| 5 | -25.218 | 6.8641E-02 | -1.3279E-01 | -1.2853E-02 | -1.4843E-02 | 1.1292E-01 | -9.8784E-02 | 2.6846E-02 |
| 6 | -6.7327 | -9.6701E-02 | 1.4158E-01 | -2.5834E-01 | 3.7952E-01 | -4.0245E-01 | 2.124E-01 | -4.0513E-02 |
| 7 | -20.315 | -9.4897E-02 | 1.3985E-01 | -1.6556E-01 | 9.413E-02 | -2.232E-02 | -7.404E-03 | 4.1603E-03 |
| 8 | -2.0463 | 3.6497E-01 | -4.6503E-01 | 5.2258E-01 | -4.284E-01 | 2.2465E-01 | -6.693E-02 | 8.4286E-03 |
| 9 | -1.6826 | 2.3092E-01 | -1.8365E-01 | 1.4736E-01 | -6.9398E-02 | 1.8514E-02 | -2.422E-03 | 5.2538E-05 |
| 10 | -4.0224 | -6.4741E-02 | 2.1143E-02 | -1.8834E-02 | 1.2105E-02 | -4.3218E-03 | 7.8758E-04 | -5.6408E-05 |
| 11 | -3.0556 | -3.4665E-02 | -2.4744E-03 | 4.6146E-03 | -1.5476E-03 | 2.563E-04 | -2.2056E-05 | 7.7834E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.48 | mm | 0.0278 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.18 | mm | 0.0494 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.98 | mm | 0.0558 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.01 | mm | 0.0481 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
