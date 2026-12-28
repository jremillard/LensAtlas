# Miniature camera lens, 6 elements, 3.91 mm, f/2.8

- lens: US9013808B2/table-1
- source: US9013808B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 2.8
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging system for
pickup". It has 6 elements and 12 aspheric surfaces. The focal length is 3.91 mm at f/2.8, with a
half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.527 | 0.504 | 1.535 / 56.3 | element 1, asphere |
| 2 | -10.63 | -0.004 | air | asphere |
| 3 | infinity | 0.074 | air | stop |
| 4 | -8.657 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 7.147 | 0.487 | air | asphere |
| 6 | -7.332 | 0.254 | 1.634 / 23.8 | element 3, asphere |
| 7 | 290.992 | 0.182 | air | asphere |
| 8 | -2.631 | 0.499 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.413 | 0.084 | air | asphere |
| 10 | -2.544 | 0.512 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.149 | 0.258 | air | asphere |
| 12 | -2.701 | 0.6 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.666 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.2701 | 2.2207E-01 | -2.0845E-01 | 2.2134E-01 | -1.8346E-01 | -1.7738E-03 | -2.0742E-02 |
| 2 | 24.064 | -8.9188E-03 | 4.5693E-02 | -2.3063E-01 | 4.0526E-01 | -5.6529E-01 | 3.206E-01 |
| 4 | 34.638 | 1.1199E-02 | 4.3721E-02 | 2.7722E-01 | -9.7712E-01 | 1.4225E+00 | -6.99E-01 |
| 5 | -28.853 | -5.3732E-03 | 6.5334E-02 | 1.2984E-01 | -3.5126E-01 | 4.5837E-01 | -1.1412E-01 |
| 6 | -1 | -3.0733E-01 | -1.2867E-01 | 3.77E-01 | -4.4963E-01 | 3.4949E-01 | 0 |
| 7 | -50 | -1.8941E-01 | -4.0718E-02 | 1.3193E-01 | -6.7261E-02 | 2.993E-02 | 0 |
| 8 | 3.4541 | 5.6955E-02 | 8.0441E-02 | -2.0499E-01 | 2.9243E-01 | -1.8032E-01 | 4.378E-02 |
| 9 | -0.68492 | 1.1319E-02 | 1.6964E-02 | 9.4847E-03 | 4.4562E-03 | 0 | 0 |
| 10 | 0.94504 | 8.6003E-03 | -5.773E-03 | -1.6335E-03 | 3.4666E-03 | 0 | 0 |
| 11 | -4.8606 | -1.1731E-01 | 1.5331E-01 | -1.374E-01 | 6.8902E-02 | -1.4837E-02 | 8.7228E-04 |
| 12 | -4.3806 | -1.0555E-02 | -2.5302E-02 | 1.2425E-02 | -9.3767E-04 | -1.6817E-04 | 1.0664E-05 |
| 13 | -10.095 | -5.9176E-02 | 1.8968E-02 | -7.0289E-03 | 1.6479E-03 | -2.219E-04 | 1.2652E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.14 | mm | 0.0491 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.28 | mm | 0.0902 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.84 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers, aspheric
  terms.
