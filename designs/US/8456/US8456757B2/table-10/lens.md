# Miniature camera lens, 5 elements, 4.27 mm, f/2.66

- lens: US8456757B2/table-10
- source: US8456757B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.66
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.27 mm at f/2.66, with a
half field of 34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.258 | air | stop |
| 2 | 1.39636 | 0.502 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.7889 | 0.104 | air | asphere |
| 4 | 5.7148 | 0.265 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.94227 | 0.243 | air | asphere |
| 6 | 3.4034 | 0.533 | 1.634 / 23.8 | element 3, asphere |
| 7 | 3.6341 | 0.516 | air | asphere |
| 8 | -7.7463 | 0.807 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.10897 | 0.436 | air | asphere |
| 10 | -1.08521 | 0.32 | 1.544 / 55.9 | element 5, asphere |
| 11 | -15.748 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.405618 | 3.20888E-02 | 3.03468E-02 | -1.17877E-02 | 7.08788E-02 | -6.36927E-02 | 3.69486E-02 |
| 3 | -1 | -3.47905E-03 | 3.72158E-02 | 6.70206E-02 | -1.77249E-01 | 4.1324E-02 | -5.88611E-03 |
| 4 | -120 | -3.61509E-04 | 5.12939E-02 | -2.89961E-02 | -1.93479E-01 | 1.54871E-01 | -1.33431E-01 |
| 5 | -13.3134 | 1.64129E-01 | -7.06107E-02 | 1.6421E-01 | -4.66965E-02 | -3.01975E-01 | 3.37864E-01 |
| 6 | -36.2559 | 3.43242E-02 | -9.40946E-02 | 9.89286E-02 | -2.78582E-02 | -2.21727E-02 | 1.18685E-02 |
| 7 | -11.9891 | 1.487E-05 | -2.37044E-03 | -1.3392E-02 | 1.36999E-02 | -7.66405E-04 | -1.65162E-03 |
| 8 | 3.21957 | -8.34866E-02 | 3.78214E-02 | 7.10918E-03 | -1.22692E-02 | 8.57666E-04 | 6.8087E-04 |
| 9 | -0.775317 | 6.25146E-02 | -2.43704E-02 | 3.50142E-02 | -9.29702E-03 | -6.94173E-05 | 9.34536E-05 |
| 10 | -1.97376 | 9.41241E-02 | -3.24026E-02 | 7.04661E-03 | -7.62283E-04 | 1.26112E-05 | 2.85286E-06 |
| 11 | -1 | 2.02655E-02 | -1.8221E-02 | 3.93128E-03 | -3.5558E-04 | -2.34308E-05 | 5.02635E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.77 | mm | 0.0382 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.59 | mm | 0.357 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.16 | mm | 0.0173 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
