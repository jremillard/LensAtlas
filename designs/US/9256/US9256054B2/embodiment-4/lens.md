# Miniature camera lens, 6 elements, 2.84 mm, f/2.2

- lens: US9256054B2/embodiment-4
- source: US9256054B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.84
- f_number: 2.2
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 2.84 mm at f/2.2,
with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.654 | 0.381 | 1.583 / 46.5 | element 1, asphere |
| 2 | 2.198 | 0.04 | air | asphere |
| 3 | 1.888 | 0.282 | 1.544 / 55.9 | element 2, asphere |
| 4 | 8.589 | 0.03 | air | asphere |
| 5 | infinity | 0.02 | air | stop |
| 6 | 2.042 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.401 | 0.173 | air | asphere |
| 8 | 5.553 | 0.318 | 1.53 / 55.8 | element 4, asphere |
| 9 | -7.593 | 0.315 | air | asphere |
| 10 | -2.482 | 0.277 | 1.64 / 23.3 | element 5, asphere |
| 11 | -3.361 | 0.043 | air | asphere |
| 12 | 1.257 | 0.558 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.982 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.7671 | -1.0863E-01 | 7.1389E-02 | -4.5083E-01 | 8.4732E-01 | -6.673E-01 | 2.1872E-01 | 0 |
| 2 | -0.034884 | -3.0626E-01 | -3.8619E-01 | 1.239E+00 | 1.4261E-01 | -2.7194E+00 | 2.2618E+00 | 0 |
| 3 | 1.8009 | -6.2163E-02 | -3.9555E-01 | 5.3105E-01 | 1.4103E+00 | -4.4166E+00 | 3.5302E+00 | 0 |
| 4 | 18.641 | 7.3608E-02 | 2.2477E-01 | -3.1762E+00 | 4.6345E+00 | 5.6979E-01 | -2.7617E+00 | 0 |
| 6 | 1.5938 | -3.5478E-01 | 3.0828E-01 | -1.1746E+00 | -2.877E+00 | 1.5133E+01 | -1.2691E+01 | 0 |
| 7 | -7.2521 | -1.6692E-02 | 2.6537E-01 | -2.7155E+00 | 9.8436E+00 | -1.7872E+01 | 1.3814E+01 | 0 |
| 8 | 20 | -2.9632E-02 | -2.4835E-01 | 1.6753E+00 | -3.9565E+00 | 1.9749E-01 | 1.1016E+01 | -1.2478E+01 |
| 9 | -20.584 | 4.9999E-02 | -7.2635E-01 | 2.5382E+00 | -4.9053E+00 | 5.3042E+00 | -2.377E+00 | 0 |
| 10 | -35.86 | 4.6362E-01 | -2.3963E+00 | 8.0263E+00 | -2.2089E+01 | 3.7846E+01 | -3.5202E+01 | 1.3174E+01 |
| 11 | -1 | -2.9895E-01 | 1.8167E+00 | -5.5603E+00 | 8.9876E+00 | -8.1231E+00 | 3.7777E+00 | -6.9229E-01 |
| 12 | -21.408 | -5.6157E-01 | 3.3538E-01 | -6.3962E-02 | -1.8444E-03 | 3.1349E-03 | 5.4227E-05 | -3.1823E-04 |
| 13 | -5.9762 | -2.5048E-01 | 1.4963E-01 | -5.946E-02 | 8.2091E-03 | 5.6244E-04 | -1.3049E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.1 | mm | 0.0728 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.38 | mm | 0.035 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.18 | mm | 0.0654 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.9 | mm | 0.135 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -28.73 | mm | 0.23 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
