# Miniature camera lens, 6 elements, 5.88 mm, f/1.45

- lens: US9977224B2/embodiment-3
- source: US9977224B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.88
- f_number: 1.45
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.88 mm at f/1.45, with a half field of 23.4 degrees.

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
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.914 | air | stop |
| 2 | 2.335 | 1.8 | 1.535 / 55.8 | element 1, asphere |
| 3 | -5.354 | 0.152 | air | asphere |
| 4 | -4.969 | 0.215 | 1.66 / 20.4 | element 2, asphere |
| 5 | -64.883 | 0.043 | air | asphere |
| 6 | 5.22 | 0.447 | 1.535 / 55.8 | element 3, asphere |
| 7 | 3.288 | 0.988 | air | asphere |
| 8 | 66.483 | 0.432 | 1.639 / 23.3 | element 4, asphere |
| 9 | -12.045 | 0.052 | air | asphere |
| 10 | -3.839 | 0.385 | 1.583 / 30.2 | element 5, asphere |
| 11 | 5.834 | 0.05 | air | asphere |
| 12 | 3.705 | 1.192 | 1.639 / 23.3 | element 6, asphere |
| 13 | 6.017 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.344 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.4452 | 1.1335E-02 | -1.4322E-03 | 9.9625E-04 | -2.9175E-04 | 1.6448E-05 | 0 | 0 |
| 3 | 5.6197 | 8.6447E-02 | -5.3809E-02 | 1.9506E-02 | -3.68E-03 | 2.9839E-04 | 0 | 0 |
| 4 | -7.5061 | 2.4004E-01 | -2.1133E-01 | 9.5299E-02 | -2.0244E-02 | 1.6744E-03 | 0 | 0 |
| 5 | -90 | 3.3215E-01 | -2.358E-01 | 2.5034E-02 | 3.9827E-02 | -1.0574E-02 | 0 | 0 |
| 6 | -19.362 | 1.841E-01 | -6.2406E-02 | -8.2844E-02 | 7.5382E-02 | -1.6042E-02 | 0 | 0 |
| 7 | -16.745 | 3.2899E-02 | 1.947E-02 | -4.6619E-02 | 2.8216E-02 | -6.5063E-03 | 0 | 0 |
| 8 | 90 | -1.1171E-01 | 8.6364E-02 | -1.7775E-01 | 1.5137E-01 | -8.3122E-02 | 2.0303E-02 | 0 |
| 9 | -27.68 | -2.8885E-01 | 3.1151E-01 | -3.3464E-01 | 2.5473E-01 | -1.132E-01 | 2.1226E-02 | 0 |
| 10 | -8.6024 | -1.9301E-01 | 2.2762E-01 | -2.2493E-01 | 1.7446E-01 | -7.787E-02 | 1.3516E-02 | 0 |
| 11 | 0.17933 | -4.6258E-02 | 1.1896E-02 | 3.5337E-03 | -6.4796E-03 | 2.2069E-03 | -2.4893E-04 | 0 |
| 12 | -34.171 | -4.7344E-02 | -2.2229E-02 | 5.0593E-02 | -3.4368E-02 | 1.1691E-02 | -1.9836E-03 | 1.3283E-04 |
| 13 | 4.9397 | -4.9004E-02 | 3.9769E-03 | 1.1691E-03 | -8.2575E-04 | 1.7145E-04 | -1.1313E-05 | -1.8092E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.88 | mm | 0.0235 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.17 | mm | 0.0654 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.06 | mm | 0.144 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16 | mm | 0.128 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.91 | mm | 0.0313 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.57 | mm | 0.101 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
