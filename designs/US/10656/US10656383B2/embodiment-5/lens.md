# Wide-angle lens, 6 elements, 2.9 mm, f/1.9

- lens: US10656383B2/embodiment-5
- source: US10656383B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 1.9
- half_field_deg: 45.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.9 mm at f/1.9, with a half field of 45.1 degrees.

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
- Half field: 45.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.898 | 0.35 | 1.544 / 56 | element 1, asphere |
| 2 | -3.282 | 0.011 | air | asphere |
| 3 | infinity | 0.039 | air | stop |
| 4 | 1.862 | 0.282 | 1.671 / 19.5 | element 2, asphere |
| 5 | 1.453 | 0.356 | air | asphere |
| 6 | 6.777 | 0.95 | 1.544 / 56 | element 3, asphere |
| 7 | -1.924 | 0.359 | air | asphere |
| 8 | -1.046 | 0.32 | 1.66 / 20.4 | element 4, asphere |
| 9 | -1.772 | 0.05 | air | asphere |
| 10 | 2.816 | 0.726 | 1.544 / 56 | element 5, asphere |
| 11 | 72.667 | 0.244 | air | asphere |
| 12 | 0.98 | 0.34 | 1.544 / 56 | element 6, asphere |
| 13 | 0.694 | 0.6 | air | asphere |
| 14 | infinity | 0.19 | 1.517 / 64.2 |  |
| 15 | infinity | 0.063 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 2.4427E-02 | -8.3444E-02 | 1.4813E-01 | -1.8325E-01 | 1.1016E-01 | -2.7155E-02 | 0 |
| 2 | -47.698 | -1.3687E-01 | 3.7052E-01 | -6.7775E-01 | 6.7259E-01 | -3.5415E-01 | 7.5709E-02 | 0 |
| 4 | -15.733 | 8.5531E-02 | -1.416E-01 | 1.1232E-01 | -8.6892E-02 | 5.968E-03 | 3.3332E-03 | 0 |
| 5 | -4.6972 | -8.8359E-02 | 1.5908E-01 | -2.3114E-01 | 1.6819E-01 | -7.3006E-02 | 1.6587E-02 | 0 |
| 6 | -23.485 | -5.006E-02 | 1.468E-01 | -5.3347E-01 | 9.7924E-01 | -1.0479E+00 | 5.7871E-01 | -1.2369E-01 |
| 7 | -3.3369 | -1.4582E-01 | 1.4598E-01 | -1.1278E-01 | -9.665E-02 | 2.1298E-01 | -1.3309E-01 | 2.8634E-02 |
| 8 | -1.3355 | -2.0585E-01 | 1.0868E+00 | -1.9064E+00 | 1.8494E+00 | -1.0179E+00 | 2.9881E-01 | -3.6559E-02 |
| 9 | -2.535 | -1.6625E-01 | 5.2965E-01 | -7.1272E-01 | 5.408E-01 | -2.2747E-01 | 4.9926E-02 | -4.4908E-03 |
| 10 | 0.86527 | 7.6264E-02 | -1.3789E-01 | 9.196E-02 | -5.1399E-02 | 1.9081E-02 | -3.899E-03 | 3.241E-04 |
| 11 | -90 | 2.3216E-01 | -1.6637E-01 | 5.8381E-02 | -1.1989E-02 | 1.4039E-03 | -8.1358E-05 | 1.4264E-06 |
| 12 | -3.8848 | -1.378E-01 | 2.5192E-02 | 1.7859E-03 | -1.2521E-03 | 1.8961E-04 | -1.2311E-05 | 2.4473E-07 |
| 13 | -2.7738 | -1.3285E-01 | 5.9067E-02 | -1.9046E-02 | 3.8506E-03 | -4.6059E-04 | 3.0449E-05 | -8.7234E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.47 | mm | 0.0518 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.64 | mm | 0.109 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.69 | mm | 0.0375 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.36 | mm | 0.0429 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.52 | mm | 0.0602 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
