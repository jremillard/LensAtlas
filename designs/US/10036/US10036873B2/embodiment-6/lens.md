# Wide-angle lens, 6 elements, 2.55 mm, f/1.89

- lens: US10036873B2/embodiment-6
- source: US10036873B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.55
- f_number: 1.89
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.55 mm at f/1.89, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 0.402 | 1.544 / 55.9 | element 1, asphere |
| 2 | -4.002 | 0.03 | air | asphere |
| 3 | 1.716 | 0.261 | 1.544 / 55.9 | element 2, asphere |
| 4 | 1.623 | 0.101 | air | asphere |
| 5 | infinity | 0.121 | air | stop |
| 6 | 12.611 | 0.464 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.467 | 0.111 | air | asphere |
| 8 | -5.926 | 0.287 | 1.66 / 20.4 | element 4, asphere |
| 9 | 9.932 | 0.279 | air | asphere |
| 10 | -3.932 | 0.787 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.639 | 0.115 | air | asphere |
| 12 | 4.542 | 0.373 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.601 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.197 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 6.1337E-02 | -3.1752E-02 | 2.3606E-02 | -1.0709E-02 | 1.6416E-03 | 0 | 0 |
| 2 | -90 | 4.3073E-02 | -5.6019E-03 | -1.0041E-02 | 3.2719E-03 | 0 | 0 | 0 |
| 3 | -1.5334 | -1.0956E-01 | -3.0265E-02 | -2.7236E-01 | 3.0534E-01 | 0 | 0 | 0 |
| 4 | -9.8268 | -1.229E-01 | 1.9449E-02 | -6.8603E-01 | 1.3853E+00 | 0 | 0 | 0 |
| 6 | -13.651 | -8.17E-02 | -7.6496E-02 | 3.0056E-03 | -5.8859E-02 | 0 | 0 | 0 |
| 7 | 1.8079 | -4.9933E-01 | 8.1342E-01 | -1.7823E+00 | 2.1184E+00 | -1.4683E+00 | 0 | 0 |
| 8 | 45.522 | -8.6991E-01 | 1.2814E+00 | -2.6341E+00 | 4.9707E+00 | -7.523E+00 | 5.4941E+00 | 0 |
| 9 | 8.2342 | -4.9119E-01 | 6.6911E-01 | -8.7373E-01 | 8.4704E-01 | -7.4263E-01 | 3.8734E-01 | 0 |
| 10 | 4.1903 | -1.0203E-01 | 3.4487E-01 | -1.3107E+00 | 2.7629E+00 | -3.123E+00 | 1.7673E+00 | -3.8866E-01 |
| 11 | -4.1389 | -4.3243E-01 | 8.5561E-01 | -1.3868E+00 | 1.4026E+00 | -7.7023E-01 | 2.1752E-01 | -2.5216E-02 |
| 12 | -66.851 | -1.1215E-01 | -6.8479E-02 | 1.0995E-01 | -6.0687E-02 | 1.787E-02 | -2.7184E-03 | 1.6657E-04 |
| 13 | -4.5372 | -1.1549E-01 | 5.7505E-02 | -2.071E-02 | 4.5637E-03 | -5.8702E-04 | 3.5945E-05 | -4.9213E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.55 | mm | 0.0102 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.22 | mm | 0.0578 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4899.27 | mm | 39.2 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.84 | mm | 0.0307 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.58 | mm | 0.0446 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.32 | mm | 0.0106 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
