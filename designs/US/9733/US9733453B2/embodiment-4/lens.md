# Miniature camera lens, 6 elements, 5.01 mm, f/2

- lens: US9733453B2/embodiment-4
- source: US9733453B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.01
- f_number: 2
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.01 mm at f/2, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.135 | 0.867 | 1.544 / 55.9 | element 1, asphere |
| 2 | 28.413 | 0.076 | air | asphere |
| 3 | infinity | -0.026 | air | stop |
| 4 | 4.107 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.116 | 0.412 | air | asphere |
| 6 | -27.946 | 0.535 | 1.544 / 55.9 | element 3, asphere |
| 7 | -25.333 | 0.201 | air | asphere |
| 8 | 3.599 | 0.497 | 1.544 / 55.9 | element 4, asphere |
| 9 | 9.735 | 0.765 | air | asphere |
| 10 | -1.224 | 0.369 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.597 | 0.05 | air | asphere |
| 12 | 1.794 | 1 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.605 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.505 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.022785 | 3.687E-03 | -1.4207E-03 | 2.7996E-03 | -9.1188E-04 | -1.0287E-04 | 1.2364E-04 | 0 |
| 2 | -30 | -3.1482E-02 | 4.6828E-02 | -3.4597E-02 | 1.2151E-02 | -2.4616E-04 | -5.8028E-04 | 0 |
| 4 | -1.5383 | -1.0065E-01 | 6.1147E-02 | -1.6412E-02 | -1.7312E-02 | 2.0285E-02 | -6.0231E-03 | 0 |
| 5 | -4.4543 | -1.4482E-02 | -1.0406E-03 | 2.1903E-02 | -2.1535E-02 | 8.0771E-03 | 9.0011E-04 | 0 |
| 6 | -30 | -6.3867E-03 | -3.8791E-02 | 4.6639E-02 | -5.3344E-02 | 2.359E-02 | 0 | 0 |
| 7 | 3 | -7.8856E-02 | 6.4645E-03 | -5.5884E-03 | 5.2117E-04 | 2.3063E-03 | 0 | 0 |
| 8 | -0.60829 | -6.8743E-02 | -1.0825E-02 | -2.6535E-03 | -1.6006E-03 | 1.0115E-03 | 1.7511E-03 | -6.9981E-04 |
| 9 | -1 | 7.6515E-03 | -2.5087E-02 | 1.7813E-03 | 1.9891E-03 | -8.3235E-04 | 9.0906E-05 | 0 |
| 10 | -7.6111 | -4.1197E-02 | -7.3067E-03 | 1.6033E-02 | -4.5683E-03 | -1.2575E-04 | 8.2435E-05 | 8.433E-06 |
| 11 | -0.56575 | 3.8342E-02 | -1.9952E-02 | 6.1135E-03 | 1.3683E-03 | -2.0682E-04 | -1.2981E-04 | 2.0785E-05 |
| 12 | -13.04 | -7.887E-02 | 2.7434E-02 | -1.1677E-02 | 3.7974E-03 | -6.9518E-04 | 6.6459E-05 | -2.6706E-06 |
| 13 | -5.4087 | -3.6041E-02 | 1.029E-02 | -2.738E-03 | 4.7626E-04 | -5.1947E-05 | 3.2537E-06 | -8.8821E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.01 | mm | 0.02 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.19 | mm | 0.0335 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.16 | mm | 0.0573 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 464.42 | mm | 3.72 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.2 | mm | 0.0816 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.77 | mm | 0.118 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 33.62 | mm | 0.269 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14, A16 of surfaces 5, 7, 9,
  10, 11 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
