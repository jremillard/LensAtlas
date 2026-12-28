# Miniature camera lens, 8 elements, 5.15 mm, f/1.54

- lens: US10571661B2/embodiment-12
- source: US10571661B2
- example: Embodiment 12, TABLE-US-00055 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 1.54
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
assembly, imaging apparatus and electronic device". It has 8 elements and 16 aspheric surfaces. The
focal length is 5.15 mm at f/1.54, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.514 | 0.313 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.413 | 0.433 | air | asphere |
| 3 | infinity | -0.325 | air | stop |
| 4 | 3.43 | 0.7 | 1.535 / 56.3 | element 2, asphere |
| 5 | 12.995 | 0.066 | air | asphere |
| 6 | 19.991 | 0.23 | 1.671 / 19.5 | element 3, asphere |
| 7 | 5.985 | 0.248 | air | asphere |
| 8 | 2.866 | 0.371 | 1.544 / 56 | element 4, asphere |
| 9 | 5.03 | 0.036 | air | asphere |
| 10 | infinity | 0.497 | air |  |
| 11 | 129.455 | 0.3 | 1.66 / 20.4 | element 5, asphere |
| 12 | 10.742 | 0.087 | air | asphere |
| 13 | -5.811 | 0.601 | 1.544 / 56 | element 6, asphere |
| 14 | -1.981 | 0.337 | air | asphere |
| 15 | -15.034 | 0.53 | 1.66 / 20.4 | element 7, asphere |
| 16 | -93.901 | 0.36 | air | asphere |
| 17 | 5.423 | 0.655 | 1.535 / 56.3 | element 8, asphere |
| 18 | 1.664 | 0.52 | air | asphere |
| 19 | infinity | 0.21 | 1.517 / 64.2 |  |
| 20 | infinity | 0.373 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.66633 | 1.3027E-03 | -1.1392E-02 | 3.1017E-03 | -5.655E-04 | -7.7201E-05 | 2.786E-05 | 0 |
| 2 | -0.97125 | 1.6921E-02 | -4.8484E-02 | 3.2988E-02 | -9.8515E-03 | 1.0727E-03 | 0 | 0 |
| 4 | 2.0543 | 1.4202E-02 | -4.0109E-02 | 2.9848E-02 | -8.5209E-03 | 7.341E-04 | 0 | 0 |
| 5 | 53.216 | -4.4904E-03 | -1.5007E-02 | 9.912E-04 | 2.4335E-03 | -6.0622E-04 | 0 | 0 |
| 6 | 78.644 | -2.9366E-02 | 3.1071E-02 | -2.7596E-02 | 1.3292E-02 | -2.4613E-03 | 1.397E-04 | 0 |
| 7 | -22.575 | -4.2209E-02 | 5.4053E-02 | -3.7235E-02 | 1.6315E-02 | -3.4984E-03 | 3.9498E-04 | 0 |
| 8 | -11.432 | 7.8521E-03 | -9.7715E-03 | -2.5535E-03 | -6.7212E-04 | 7.9918E-04 | -4.374E-05 | 0 |
| 9 | -5.557 | -6.0229E-03 | -1.2755E-02 | 9.3099E-03 | -1.151E-02 | 4.9664E-03 | -7.4607E-04 | 0 |
| 11 | 42.796 | -1.1821E-01 | 7.9211E-02 | -8.3018E-02 | 5.1991E-02 | -1.8492E-02 | 3.2017E-03 | -1.8378E-04 |
| 12 | 20.559 | -1.6205E-01 | 2.5311E-01 | -3.228E-01 | 2.1519E-01 | -7.6447E-02 | 1.3647E-02 | -9.4854E-04 |
| 13 | 9.351 | -4.2753E-02 | 2.2866E-01 | -3.462E-01 | 2.4711E-01 | -9.2786E-02 | 1.7678E-02 | -1.3415E-03 |
| 14 | -0.87089 | 9.4986E-02 | -9.8505E-02 | 5.4376E-02 | -1.5946E-02 | 1.638E-03 | 2.1726E-04 | -4.324E-05 |
| 15 | -82.435 | 1.269E-01 | -1.6808E-01 | 1.1598E-01 | -5.5977E-02 | 1.7978E-02 | -3.7392E-03 | 4.5524E-04 |
| 16 | -90 | 4.5484E-02 | -5.2025E-02 | 2.333E-02 | -6.6821E-03 | 1.142E-03 | -1.0553E-04 | 3.9941E-06 |
| 17 | -3.843 | -1.9948E-01 | 1.0579E-01 | -5.0978E-02 | 1.9608E-02 | -5.1803E-03 | 8.9321E-04 | -9.604E-05 |
| 18 | -7.7071 | -5.9989E-02 | 2.1113E-02 | -5.1986E-03 | 7.9856E-04 | -6.384E-05 | 4.5237E-07 | 3.5257E-07 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |
| 15 | -2.5336E-05 | 0 |
| 16 | 0 | 0 |
| 17 | 5.8252E-06 | -1.5148E-07 |
| 18 | -2.6434E-08 | 6.2584E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | TABLE-US-00055 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16.06 | mm | 0.128 | printed | TABLE-US-00055 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.5 | mm | 0.068 | printed | TABLE-US-00055 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.82 | mm | 0.103 | printed | TABLE-US-00055 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.55 | mm | 0.0924 | printed | TABLE-US-00055 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.77 | mm | 0.142 | printed | TABLE-US-00055 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.24 | mm | 0.0419 | printed | TABLE-US-00055 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -27.2 | mm | 0.218 | printed | TABLE-US-00055 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00055 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
