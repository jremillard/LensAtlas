# Wide-angle lens, 6 elements, 2.87 mm, f/2.12

- lens: US10082646B2/embodiment-5
- source: US10082646B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.12
- half_field_deg: 48.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.87 mm at f/2.12, with a half field of 48.5 degrees.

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
- Half field: 48.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.265 | 0.279 | 1.545 / 56.1 | element 1, asphere |
| 2 | -5.892 | -0.031 | air | asphere |
| 3 | infinity | 0.131 | air | stop |
| 4 | -3.035 | 0.475 | 1.534 / 55.9 | element 2, asphere |
| 5 | -2.217 | 0.087 | air | asphere |
| 6 | 2.023 | 0.24 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.948 | 0.436 | air | asphere |
| 8 | -1.133 | 0.28 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.302 | 0.03 | air | asphere |
| 10 | 29.502 | 0.803 | 1.544 / 56 | element 5, asphere |
| 11 | -0.644 | 0.03 | air | asphere |
| 12 | 5.898 | 0.416 | 1.544 / 56 | element 6, asphere |
| 13 | 0.638 | 0.8 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.367 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.12 | -1.3549E-01 | -2.0888E-01 | 2.7495E-01 | -6.9544E-01 | 9.3635E-01 | -3.7269E-01 | 0 |
| 2 | -13.224 | -9.3553E-02 | -1.5356E-01 | 1.3343E-01 | 1.2684E-01 | -2.7702E-01 | 2.4875E-01 | 0 |
| 4 | 4.0432 | 1.4308E-01 | -3.712E-01 | 1.0242E+00 | -2.5298E+00 | 4.0324E+00 | -4.1285E+00 | 1.5389E+00 |
| 5 | 2.8343 | -1.1791E-01 | -5.9273E-02 | 3.8538E-03 | 7.5575E-01 | -2.368E+00 | 2.6984E+00 | -1.2055E+00 |
| 6 | -35.693 | 1.9245E-01 | -1.5582E+00 | 3.2334E+00 | -4.7826E+00 | 4.0604E+00 | -1.5523E+00 | 1.7002E-01 |
| 7 | -2.7423 | 9.0772E-03 | -5.1552E-01 | 9.5003E-01 | -1.029E+00 | 7.3192E-01 | -3.1044E-01 | 5.4741E-02 |
| 8 | -5.3274 | 3.5841E-02 | -5.1164E-01 | 1.1875E+00 | -9.2783E-01 | 2.0612E-01 | 7.678E-02 | -3.4204E-02 |
| 9 | -62.28 | -2.592E-01 | 7.0873E-01 | -1.5487E+00 | 1.8943E+00 | -1.3584E+00 | 5.4158E-01 | -9.0173E-02 |
| 10 | 90 | -1.7819E-01 | 4.9242E-01 | -6.2226E-01 | 4.7364E-01 | -2.1704E-01 | 5.4113E-02 | -5.6893E-03 |
| 11 | -3.4807 | -1.2153E-01 | -1.4654E-03 | 2.8307E-01 | -2.4938E-01 | 9.3518E-02 | -1.6877E-02 | 1.205E-03 |
| 12 | -6.9627 | -5.9481E-02 | 4.1086E-02 | -4.614E-02 | 2.1967E-02 | -4.8921E-03 | 5.2188E-04 | -2.1617E-05 |
| 13 | -5.3122 | -4.5386E-02 | 1.4551E-02 | -5.8218E-03 | 1.4837E-03 | -2.1697E-04 | 1.6256E-05 | -4.7676E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.58 | mm | 0.0366 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.83 | mm | 0.103 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 288.98 | mm | 2.31 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.85 | mm | 0.0308 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.17 | mm | 0.00936 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.35 | mm | 0.0108 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 292.381): very weak element (f about 290); the
  3-decimal rounding of radii and thickness spans f = 276 to 311.
