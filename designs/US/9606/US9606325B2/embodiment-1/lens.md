# Miniature camera lens, 5 elements, 5.21 mm, f/2.84

- lens: US9606325B2/embodiment-1
- source: US9606325B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.21
- f_number: 2.84
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.21 mm at f/2.84, with a half field of 23.5 degrees.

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
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.301 | air | stop |
| 2 | 1.526 | 0.583 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.536 | 0.036 | air | asphere |
| 4 | 4.524 | 0.263 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.642 | 0.544 | air | asphere |
| 6 | -2.647 | 0.258 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.866 | 1.005 | air | asphere |
| 8 | 31.668 | 0.678 | 1.639 / 23.5 | element 4, asphere |
| 9 | -24.367 | 0.303 | air | asphere |
| 10 | 4.483 | 0.546 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.133 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.25155 | 1.2167E-02 | 7.1948E-03 | -1.7281E-02 | 2.4968E-02 | -1.574E-02 | 0 |
| 3 | 28.553 | 7.9442E-02 | -1.5758E-01 | 2.3352E-01 | -1.6347E-01 | 3.3695E-02 | 6.8017E-11 |
| 4 | -41.329 | 3.7244E-02 | -1.6147E-01 | 3.1994E-01 | -2.2014E-01 | 3.2719E-02 | -9.4084E-11 |
| 5 | -2.9514 | 3.166E-03 | 1.0167E-01 | -1.5188E-01 | 4.838E-01 | -3.5223E-01 | 0 |
| 6 | 3.9857 | 8.8119E-02 | 1.3864E-02 | 5.7561E-02 | 2.0646E-01 | -1.8958E-01 | 0 |
| 7 | 9.4907 | 8.6447E-02 | 2.6139E-02 | 2.1804E-02 | 1.2436E-01 | -8.9434E-02 | 0 |
| 8 | 28.553 | -9.8747E-03 | -3.9146E-02 | 1.3336E-02 | -9.8671E-04 | 1.0401E-04 | 0 |
| 9 | 28.553 | -3.3891E-03 | -4.6251E-02 | 3.0765E-02 | -9.5093E-03 | 1.1711E-03 | 0 |
| 10 | -4.7133 | -1.4957E-01 | 3.1019E-02 | 1.5469E-02 | -8.5488E-03 | 1.1239E-03 | 0 |
| 11 | -0.61259 | -1.916E-01 | 7.815E-02 | -2.4204E-02 | 5.3711E-03 | -8.0992E-04 | 5.7133E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.21 | mm | 0.0208 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.43 | mm | 0.0194 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.18 | mm | 0.0334 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.67 | mm | 0.133 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.65 | mm | 0.173 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.14 | mm | 0.0651 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
