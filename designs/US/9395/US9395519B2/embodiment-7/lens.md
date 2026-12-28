# Miniature camera lens, 6 elements, 5.02 mm, f/2.25

- lens: US9395519B2/embodiment-7
- source: US9395519B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.02
- f_number: 2.25
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 5.02 mm at f/2.25, with a half field of 36.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.145 | 0.422 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.012 | 0.058 | air | asphere |
| 3 | 1.801 | 0.529 | 1.57 / 57 | element 2, asphere |
| 4 | 35.744 | 0.009 | air | asphere |
| 5 | infinity | 0.041 | air | stop |
| 6 | 68.75 | 0.3 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.936 | 0.664 | air | asphere |
| 8 | 8.062 | 0.398 | 1.639 / 23.5 | element 4, asphere |
| 9 | 8.609 | 0.701 | air | asphere |
| 10 | 9.201 | 1.208 | 1.57 / 57 | element 5, asphere |
| 11 | -1.436 | 0.05 | air | asphere |
| 12 | -4.368 | 0.45 | 1.57 / 57 | element 6, asphere |
| 13 | 1.361 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.321 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.13983 | -2.3124E-02 | -2.2698E-03 | 1.8069E-03 | -4.9032E-03 | -3.6837E-04 | 2.9144E-03 | -8.3079E-04 |
| 2 | -5.5598 | -1.0332E-01 | 2.4343E-02 | 8.3875E-03 | 7.9787E-03 | -8.3822E-03 | 2.905E-03 | 7.071E-06 |
| 3 | -8.5113 | 2.9122E-02 | -1.1436E-01 | 1.2437E-01 | -4.9634E-02 | 5.0324E-03 | 1.527E-03 | 1.7042E-07 |
| 4 | -1 | -4.8303E-02 | 6.3024E-02 | -5.6175E-02 | -5.3081E-03 | 3.7898E-02 | -2.0934E-02 | 3.4646E-03 |
| 6 | 90 | -4.5611E-02 | 1.3384E-01 | -1.3707E-01 | 6.6686E-02 | -4.0774E-03 | -5.1825E-03 | 7.8428E-04 |
| 7 | 9.2503 | -1.6929E-02 | 7.2348E-02 | -9.9469E-02 | 7.2624E-02 | -2.4646E-02 | 1.215E-03 | 5.2802E-04 |
| 8 | 10.92 | -8.4711E-02 | 9.3727E-02 | -1.6978E-01 | 1.8044E-01 | -1.1504E-01 | 3.9709E-02 | -5.7245E-03 |
| 9 | 16.412 | -8.297E-02 | 7.1166E-02 | -9.3476E-02 | 7.4627E-02 | -3.5803E-02 | 9.5109E-03 | -1.0558E-03 |
| 10 | 5.0501 | -2.5637E-02 | 2.2558E-02 | -1.9157E-02 | 7.3993E-03 | -2.0435E-03 | 3.6138E-04 | -2.6545E-05 |
| 11 | -9.1952 | -4.3336E-03 | 3.7423E-02 | -1.9304E-02 | 4.1159E-03 | -3.9265E-04 | 9.3772E-06 | 5.1289E-07 |
| 12 | 0.90882 | -1.4765E-02 | 2.1342E-02 | -7.143E-03 | 1.382E-03 | -1.5406E-04 | 8.6717E-06 | -1.7744E-07 |
| 13 | -9.359 | -3.7977E-02 | 1.3185E-02 | -3.6532E-03 | 6.209E-04 | -5.9052E-05 | 2.8695E-06 | -5.552E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.02 | mm | 0.0201 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 502.16 | mm | 4.02 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.55 | mm | 0.0524 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 154.55 | mm | 1.24 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.77 | mm | 0.0142 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
