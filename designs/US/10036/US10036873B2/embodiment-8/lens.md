# Wide-angle lens, 6 elements, 3.71 mm, f/2.25

- lens: US10036873B2/embodiment-8
- source: US10036873B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2.25
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.71 mm at f/2.25, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -117.607 | 0.644 | 1.544 / 55.9 | element 1, asphere |
| 2 | -3.162 | 0.136 | air | asphere |
| 3 | 1.756 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 4 | 1.258 | 0.227 | air | asphere |
| 5 | infinity | 0.115 | air | stop |
| 6 | 33.735 | 0.636 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.748 | 0.032 | air | asphere |
| 8 | 13.065 | 0.279 | 1.639 / 23.5 | element 4, asphere |
| 9 | 3.486 | 0.204 | air | asphere |
| 10 | infinity | 0.573 | air |  |
| 11 | -1.922 | 0.863 | 1.544 / 55.9 | element 5, asphere |
| 12 | -0.87 | 0.04 | air | asphere |
| 13 | -28.074 | 0.902 | 1.566 / 41 | element 6, asphere |
| 14 | 1.199 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -63.058 | 1.2587E-02 | -4.0157E-03 | 1.2648E-03 | -2.139E-04 | 1.5554E-05 | 0 | 0 |
| 2 | -41.638 | 4.9053E-03 | -5.6421E-04 | 2.7012E-04 | -8.5196E-05 | 1.0823E-05 | 0 | 0 |
| 3 | -2.4642 | 3.289E-02 | -9.6933E-02 | 4.991E-02 | -1.6526E-02 | -1.347E-02 | 0 | 0 |
| 4 | -3.7298 | 3.4134E-02 | 1.8788E-02 | -1.0751E-01 | 9.048E-02 | 0 | 0 | 0 |
| 6 | -89.383 | -2.8861E-02 | 8.0538E-03 | -2.77E-02 | 1.7709E-02 | 1.0099E-03 | 1.2341E-02 | 0 |
| 7 | -1.2071 | -3.1538E-02 | 9.8648E-03 | -6.1191E-02 | 2.1055E-02 | 1.5287E-03 | -6.1325E-03 | 0 |
| 8 | -9.9323 | -7.7521E-02 | 1.4556E-01 | -1.9921E-01 | 1.4303E-01 | -5.212E-02 | 7.36E-03 | 0 |
| 9 | -48.355 | 3.4844E-02 | -4.4998E-02 | 6.767E-02 | -7.5492E-02 | 4.8895E-02 | -1.622E-02 | 2.1329E-03 |
| 11 | -2.0108 | -7.7927E-02 | 2.3151E-02 | -2.6787E-02 | 6.921E-02 | -5.1915E-02 | 1.7217E-02 | -2.2726E-03 |
| 12 | -3.8716 | -2.6133E-01 | 2.7324E-01 | -2.3096E-01 | 1.2946E-01 | -3.9341E-02 | 5.9379E-03 | -3.5192E-04 |
| 13 | 3.2796 | -2.8421E-02 | 1.4022E-02 | -4.4338E-03 | 8.5624E-04 | -9.3401E-05 | 5.3214E-06 | -1.239E-07 |
| 14 | -7.8734 | -3.1158E-02 | 8.4452E-03 | -1.7797E-03 | 2.3879E-04 | -2.1595E-05 | 1.1714E-06 | -2.7276E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.96 | mm | 0.0477 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.64 | mm | 0.0691 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.07 | mm | 0.0246 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.53 | mm | 0.0602 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.01 | mm | 0.0161 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
