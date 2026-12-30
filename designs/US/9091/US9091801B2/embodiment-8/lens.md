# Miniature camera lens, 5 elements, 3.82 mm, f/2.2

- lens: US9091801B2/embodiment-8
- source: US9091801B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.2
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm at f/2.2, with a half field
of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.255 | air | stop |
| 2 | 1.506 | 0.559 | 1.535 / 55.7 | element 1, asphere |
| 3 | 3.434 | 0.05 | air | asphere |
| 4 | 3.142 | 0.244 | 1.543 / 56.5 | element 2, asphere |
| 5 | 3.841 | 0.443 | air | asphere |
| 6 | -4.936 | 0.355 | 1.634 / 23.8 | element 3, asphere |
| 7 | -5.883 | 0.49 | air | asphere |
| 8 | 28.331 | 0.415 | 1.583 / 30.2 | element 4, asphere |
| 9 | 7.954 | 0.09 | air | asphere |
| 10 | 1.833 | 0.978 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.495 | 0.45 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.12346 | -1.8157E-02 | 8.2283E-02 | -2.3762E-01 | 3.1299E-01 | -2.0931E-01 | 4.3794E-02 | 7.8381E-04 |
| 3 | -30 | -1.0745E-01 | -1.3304E-01 | 7.7007E-01 | -1.3526E+00 | 1.2662E+00 | -4.7683E-01 | 0 |
| 4 | -4.9786 | -2.447E-01 | 4.6385E-02 | 6.8759E-01 | -1.1821E+00 | 9.9409E-01 | -2.9315E-01 | 0 |
| 5 | -3.7701 | -8.2023E-02 | -4.1113E-02 | 2.6691E-01 | -1.5525E-01 | -3.8329E-01 | 3.6402E-01 | 0 |
| 6 | 5 | -1.6085E-01 | -1.9083E-01 | -2.348E-01 | 2.0969E+00 | -5.0537E+00 | 5.2338E+00 | -1.9447E+00 |
| 7 | -14.439 | -1.0917E-01 | -5.2213E-02 | -5.7076E-01 | 1.9328E+00 | -2.6397E+00 | 1.7543E+00 | -4.3463E-01 |
| 8 | 5 | 3.1183E-01 | -5.9009E-01 | 5.7072E-01 | -3.9378E-01 | 1.5783E-01 | -3.0195E-02 | 1.9712E-03 |
| 9 | -9.0908 | 1.2505E-01 | -1.6324E-01 | 8.9614E-02 | -3.8718E-02 | 1.224E-02 | -2.146E-03 | 1.4975E-04 |
| 10 | -1.6809 | -3.3515E-01 | 2.0175E-01 | -7.208E-02 | 1.6717E-02 | -2.43E-03 | 1.9975E-04 | -7.0999E-06 |
| 11 | -3.5257 | -1.5152E-01 | 8.5755E-02 | -3.84E-02 | 1.132E-02 | -1.9632E-03 | 1.7934E-04 | -6.6349E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.55 | mm | 0.0364 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 28.27 | mm | 0.226 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -56.63 | mm | 0.453 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.1 | mm | 0.153 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3987.11 | mm | 31.9 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 6592.32): nearly powerless 5th element (printed
  3987.11, calc about 6590), meaningless at table precision.
