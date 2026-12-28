# Miniature camera lens, 5 elements, 3.82 mm, f/2.5

- lens: US9091801B2/embodiment-2
- source: US9091801B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.5
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm at f/2.5, with a half field
of 35.9 degrees.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.974 | 0.566 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.569 | 0.1 | air | asphere |
| 4 | -2.244 | 0.358 | 1.64 / 23.3 | element 2, asphere |
| 5 | -1.97 | 0.1 | air | asphere |
| 6 | 4.325 | 0.264 | 1.65 / 21.4 | element 3, asphere |
| 7 | 1.888 | 0.563 | air | asphere |
| 8 | 6.437 | 0.524 | 1.53 / 55.8 | element 4, asphere |
| 9 | 3.08 | 0.267 | air | asphere |
| 10 | 1.632 | 0.879 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.538 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.235 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.2128 | -1.0947E-02 | 4.1866E-02 | -4.0302E-01 | 6.3384E-01 | -5.0798E-01 | -2.9605E-02 |
| 3 | -1 | -2.0657E-01 | -9.1089E-02 | 8.8187E-01 | -2.0878E+00 | 1.6257E+00 | -2.668E-01 |
| 4 | 4.714 | -3.9139E-02 | 3.2752E-01 | 1.9975E-01 | -1.4284E+00 | 1.3379E+00 | 0 |
| 5 | 0.27851 | 1.722E-01 | 1.1475E-01 | -4.3344E-01 | 2.288E-01 | 4.0452E-02 | 0 |
| 6 | -0.70121 | 1.7596E-02 | -5.2832E-03 | -2.4984E-01 | 2.7943E-01 | -7.5201E-02 | 0 |
| 7 | -6.2164 | -1.4894E-02 | 8.3736E-02 | -1.0249E-01 | -2.8949E-02 | 1.6974E-01 | -8.1199E-02 |
| 8 | -1 | -3.9036E-02 | 3.6838E-02 | -6.7145E-02 | 5.6836E-02 | -3.1027E-02 | 6.001E-03 |
| 9 | -10 | -1.8798E-01 | 1.4859E-01 | -5.876E-02 | 9.0031E-03 | 8.5157E-04 | -3.4542E-04 |
| 10 | -1.463 | -2.7911E-01 | 4.9914E-02 | 1.2857E-02 | -3.4909E-03 | -1.16E-04 | 3.4856E-05 |
| 11 | -0.81118 | -1.8074E-01 | 5.5222E-02 | -1.5819E-02 | 3.1924E-03 | -3.9272E-04 | 2.0669E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.73 | mm | 0.134 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.39 | mm | 0.0431 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.78 | mm | 0.0942 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 22.19 | mm | 0.178 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
