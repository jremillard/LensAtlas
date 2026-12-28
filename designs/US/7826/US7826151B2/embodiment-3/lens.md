# Miniature camera lens, 5 elements, 3.82 mm, f/2.8

- lens: US7826151B2/embodiment-3
- source: US7826151B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.8
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm at f/2.8,
with a half field of 32.6 degrees.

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
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.038 | air | stop |
| 2 | 1.97505 | 0.619 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.5009 | 0.208 | air | asphere |
| 4 | -6.5734 | 0.457 | 1.632 / 23.4 | element 2, asphere |
| 5 | 5.7286 | 0.726 | air | asphere |
| 6 | -2.46821 | 0.442 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.45351 | 0.07 | air | asphere |
| 8 | 1.92135 | 0.5 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.86875 | 0.2 | air | asphere |
| 10 | 7.0366 | 0.446 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.79673 | 0.5 | air | asphere |
| 12 | infinity | 0.55 | 1.517 / 64.2 |  |
| 13 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.0905029 | -6.23356E-03 | -1.00111E-02 | -4.91068E-02 | 1.22597E-02 | 0 |
| 3 | -1 | -2.22204E-02 | -1.36874E-01 | 8.59699E-02 | -3.83427E-02 | 0 |
| 4 | 14.083 | -3.25962E-02 | -2.5382E-01 | 2.90832E-01 | -8.90063E-02 | 0 |
| 5 | -16.7187 | 3.06667E-02 | -2.31584E-01 | 2.69048E-01 | -1.41802E-01 | 3.13361E-02 |
| 6 | -4.11064 | 3.00032E-01 | -2.30071E-01 | 8.86575E-02 | -1.33785E-02 | -7.34373E-03 |
| 7 | -0.866158 | 1.96052E-01 | 1.40082E-02 | -3.62703E-02 | 8.22598E-03 | 0 |
| 8 | -4.88703 | -1.32396E-01 | 3.1897E-02 | -5.81289E-03 | -5.35146E-04 | 0 |
| 9 | -4.37347 | -8.86036E-02 | 2.78597E-02 | -1.12211E-02 | 2.05881E-03 | -1.874E-04 |
| 10 | -20 | -1.27544E-02 | 9.139E-04 | 3.42219E-04 | 9.50879E-05 | -1.87141E-05 |
| 11 | -8.89658 | -4.40696E-02 | 5.60032E-03 | 5.9004E-04 | -1.14925E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.77 | mm | 0.0382 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 53.39 | mm | 0.427 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.69 | mm | 0.0375 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
