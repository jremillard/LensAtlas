# Miniature camera lens, 5 elements, 4.96 mm, f/2.53

- lens: US10437017B2/embodiment-4
- source: US10437017B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.96
- f_number: 2.53
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 4.96 mm at f/2.53, with a half field of 29.7 degrees.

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
- Half field: 29.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.412 | air | stop |
| 2 | 1.402 | 0.696 | 1.544 / 56 | element 1, asphere |
| 3 | 24.259 | 0.166 | air | asphere |
| 4 | -10.547 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.785 | 0.319 | air | asphere |
| 6 | -10.671 | 0.441 | 1.66 / 20.4 | element 3, asphere |
| 7 | -7.146 | 0.91 | air | asphere |
| 8 | 2.331 | 0.358 | 1.511 / 56.8 | element 4, asphere |
| 9 | 1.622 | 0.33 | air | asphere |
| 10 | 10.255 | 0.68 | 1.634 / 23.8 | element 5, asphere |
| 11 | 6.898 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.395 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.28184 | 1.5281E-02 | 1.2608E-02 | 4.6637E-03 | 1.8625E-03 | 6.0768E-03 | 0 | 0 |
| 3 | -2.7138 | -4.5359E-03 | 1.1412E-01 | -1.6185E-01 | 1.6162E-01 | -8.8849E-02 | 0 | 0 |
| 4 | -22.479 | -1.3529E-02 | 3.0782E-01 | -4.805E-01 | 3.7556E-01 | -1.76E-01 | 0 | 0 |
| 5 | -26.188 | 1.8576E-02 | 4.4199E-01 | -1.0423E+00 | 2.0149E+00 | -2.1965E+00 | 1.0058E+00 | 0 |
| 6 | -98.717 | -1.9449E-01 | 2.1488E-01 | -2.4302E-01 | 5.1504E-01 | -4.7873E-01 | 1.4812E-01 | 0 |
| 7 | -4.1364 | -1.3506E-01 | 2.1242E-01 | -2.9779E-01 | 4.2542E-01 | -2.7753E-01 | 6.6702E-02 | 0 |
| 8 | -0.48489 | -2.7214E-01 | 1.0681E-01 | -9.2219E-02 | 6.8225E-02 | -2.5619E-02 | 4.7995E-03 | -3.6486E-04 |
| 9 | -5.9642 | -1.194E-01 | 1.4339E-02 | 4.2527E-03 | -4.6502E-03 | 2.3102E-03 | -5.6383E-04 | 5.0744E-05 |
| 10 | 19.749 | -8.0011E-02 | 3.9405E-02 | -1.339E-02 | 2.4676E-03 | -1.8561E-04 | -7.1614E-06 | 1.1788E-06 |
| 11 | -4.2111 | -6.7118E-02 | 1.6197E-02 | 2.7224E-03 | -2.8144E-03 | 7.1185E-04 | -8.1063E-05 | 3.5901E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.96 | mm | 0.0198 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.33 | mm | 0.0346 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 31.22 | mm | 0.25 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.59 | mm | 0.101 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -36.08 | mm | 0.289 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
