# Miniature camera lens, 5 elements, 3.62 mm, f/1.89

- lens: US10539804B2/embodiment-3
- source: US10539804B2
- example: Embodiment 3, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 1.89
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, camera
module and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.62
mm at f/1.89, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.334 | air | stop |
| 2 | 1.414 | 0.589 | 1.545 / 56 | element 1, asphere |
| 3 | 5.584 | 0.06 | air | asphere |
| 4 | 6.584 | 0.239 | 1.669 / 19.5 | element 2, asphere |
| 5 | 3.082 | 0.188 | air | asphere |
| 6 | infinity | 0.145 | air |  |
| 7 | 61.926 | 0.51 | 1.544 / 56 | element 3, asphere |
| 8 | -39.832 | 0.364 | air | asphere |
| 9 | -17.354 | 0.567 | 1.544 / 56 | element 4, asphere |
| 10 | -1.122 | 0.244 | air | asphere |
| 11 | -3.377 | 0.356 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.32 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.361 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0434 | 3.2168E-02 | 5.2179E-02 | -7.2934E-02 | -2.3907E-02 | 1.4817E-01 | -1.2662E-01 | 0 |
| 3 | -6.9124 | -2.682E-01 | 4.1018E-01 | -1.0431E-01 | -5.4115E-01 | 5.6947E-01 | -1.9199E-01 | 0 |
| 4 | 7.4219 | -3.4563E-01 | 7.8306E-01 | -5.018E-01 | -4.1632E-01 | 7.8159E-01 | -3.1169E-01 | 0 |
| 5 | 7.0785 | -1.55E-01 | 3.924E-01 | 5.3438E-02 | -9.9651E-01 | 1.282E+00 | -4.2827E-01 | 0 |
| 7 | -90 | -1.5221E-01 | -5.0688E-01 | 2.8895E+00 | -9.1924E+00 | 1.6351E+01 | -1.5687E+01 | 6.3082E+00 |
| 8 | -79.774 | -1.2898E-01 | -2.3196E-01 | 6.6284E-01 | -1.4024E+00 | 1.7221E+00 | -1.1492E+00 | 3.2541E-01 |
| 9 | 30.077 | 1.0375E-03 | 8.7018E-03 | -3.4047E-01 | 5.9214E-01 | -5.3338E-01 | 2.3979E-01 | -4.1504E-02 |
| 10 | -0.97347 | 3.1597E-01 | -3.7353E-01 | 2.8623E-01 | -1.1987E-01 | 2.8612E-02 | -3.8053E-03 | 2.1493E-04 |
| 11 | 0.26127 | -8.9684E-02 | -1.2952E-01 | 2.0238E-01 | -1.0233E-01 | 2.6044E-02 | -3.4084E-03 | 1.8348E-04 |
| 12 | -8.3924 | -1.4758E-01 | 8.3479E-02 | -3.4417E-02 | 9.4688E-03 | -1.6961E-03 | 1.781E-04 | -8.0743E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.91 | mm | 0.0713 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.63 | mm | 0.357 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.73 | mm | 0.0138 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
