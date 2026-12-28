# Wide-angle lens, 5 elements, 2.79 mm, f/2

- lens: US10215955B2/embodiment-1
- source: US10215955B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2
- half_field_deg: 45.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.79 mm at f/2, with a half field of 45.9 degrees.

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
- Half field: 45.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.168 | air | stop |
| 2 | 1.459 | 0.394 | 1.545 / 56 | element 1, asphere |
| 3 | 3.699 | 0.288 | air | asphere |
| 4 | -6.096 | 0.339 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.771 | 0.042 | air | asphere |
| 6 | -4.224 | 0.32 | 1.66 / 20.4 | element 3, asphere |
| 7 | infinity | 0.227 | air | asphere |
| 8 | -1.436 | 0.814 | 1.559 / 40.4 | element 4, asphere |
| 9 | -0.615 | 0.035 | air | asphere |
| 10 | 3.645 | 0.465 | 1.614 / 26 | element 5, asphere |
| 11 | 0.699 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.339 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2898 | -1.922E-02 | 1.4884E-01 | -8.3338E-01 | 1.731E+00 | -1.6128E+00 | 0 | 0 |
| 3 | -27.421 | 5.3533E-02 | -3.8619E-01 | 1.0182E+00 | -2.8559E+00 | 2.5676E+00 | -6.0195E-01 | 0 |
| 4 | 18.522 | -1.673E-01 | -2.7004E-01 | -1.8739E+00 | 1.5237E+01 | -5.589E+01 | 8.9817E+01 | -4.9761E+01 |
| 5 | -37.557 | -1.0218E+00 | 2.4336E+00 | -5.3482E+00 | 8.4944E+00 | -1.2297E+01 | 1.3494E+01 | -5.4809E+00 |
| 6 | -3.4667 | -4.1348E-01 | 5.5888E-01 | -1.4416E-01 | -2.3618E+00 | 4.3391E+00 | -2.465E+00 | 0 |
| 7 | -1 | -2.621E-01 | 5.2753E-01 | -8.1134E-01 | 7.6479E-01 | -3.666E-01 | 6.9962E-02 | 0 |
| 8 | -3.5967 | -3.2999E-01 | 6.0831E-01 | -5.6504E-01 | 6.7543E-01 | -5.9158E-01 | 2.5532E-01 | -4.1946E-02 |
| 9 | -3.3415 | -2.9703E-01 | 3.3527E-01 | -2.9458E-01 | 2.0953E-01 | -7.4724E-02 | 9.6869E-03 | 0 |
| 10 | 1.0731 | -4.2583E-02 | -2.8212E-02 | 1.3663E-02 | -3.1681E-03 | 4.3482E-04 | -2.8111E-05 | 0 |
| 11 | -6.0671 | -2.9621E-02 | -2.4451E-03 | 2.7061E-03 | -9.8673E-04 | 1.9064E-04 | -1.8813E-05 | 6.9575E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.17 | mm | 0.0334 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.47 | mm | 0.0358 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.4 | mm | 0.0512 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.42 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
