# Miniature camera lens, 5 elements, 2.69 mm, f/2

- lens: US11754814B2/example-3
- source: US11754814B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.69
- f_number: 2
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 2.69 mm at f/2, with a half field of 42.9
degrees.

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
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.095 | air | stop |
| 2 | 1.7241 | 0.6394 | 1.544 / 55.86 | element 1, asphere |
| 3 | 24.5198 | 0.2645 | air | asphere |
| 4 | -7.0905 | 0.3826 | 1.671 / 19.45 | element 2, asphere |
| 5 | -159.8378 | 0.2036 | air | asphere |
| 6 | -2.4555 | 0.4843 | 1.544 / 55.86 | element 3, asphere |
| 7 | -0.9741 | 0.0418 | air | asphere |
| 8 | 8.6888 | 0.29 | 1.671 / 19.48 | element 4, asphere |
| 9 | 4.3039 | 0.2078 | air | asphere |
| 10 | 1.0679 | 0.33 | 1.544 / 55.86 | element 5, asphere |
| 11 | 0.6611 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.563 / 51.3 |  |
| 13 | infinity | 0.3964 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.992709E-02 | 9.175217E-02 | -6.2853085E-01 | 1.288895E+00 | -1.211958E+00 | 1.500982E-03 | 0 |
| 3 | 0 | -1.733135E-01 | -8.4132886E-02 | -1.526177E-01 | -1.551019E-01 | 5.828682E-01 | -4.717218E-01 | 0 |
| 4 | 0 | -3.877875E-01 | 3.007925E-01 | -1.803132E+00 | 2.795328E+00 | -1.09987E+00 | -1.661425E-01 | 0 |
| 5 | 0 | -2.742323E-01 | 6.336667E-01 | -1.338173E+00 | 1.427221E+00 | -7.8553776E-01 | 1.8E-01 | 0 |
| 6 | 0 | -3.22101E-01 | 1.150857E+00 | -5.567719E-01 | -2.112198E+00 | 3.973062E+00 | -2.872331E+00 | 7.8268E-01 |
| 7 | -4.118862 | -6.471027E-01 | 1.754452E+00 | -3.222746E+00 | 4.293519E+00 | -3.542476E+00 | 1.564534E+00 | -2.726496E-01 |
| 8 | -1 | 2.256261E-01 | -2.302546E-01 | -2.277997E-01 | 5.692864E-01 | -4.642349E-01 | 1.9135095E-01 | -2.878091E-02 |
| 9 | 0 | 3.577367E-01 | -7.97484E-01 | 8.431325E-01 | -5.876331E-01 | 2.742723E-01 | -8.606225E-02 | 1.821358E-02 |
| 10 | -10.56317 | -7.956763E-02 | -1.959566E-01 | 2.159353E-01 | -9.658822E-02 | 2.356055E-02 | -3.119005E-03 | 1.798368E-04 |
| 11 | -4.1719375 | -1.649996E-01 | 4.433314E-02 | 1.560209E-02 | -2.565796E-02 | 1.480276E-02 | -4.88318E-03 | 8.269084E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -2.431615E-03 | 1.5358025E-04 |
| 10 | 1.581286E-06 | -4.577922E-07 |
| 11 | -7.533516E-05 | 2.716481E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.69 | mm | 0.0108 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.9 deg | 2.52 | mm | 0.0504 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there.
  Rays that enter at more than 37.8 degrees miss surface 8. No single misprint was found that
  explains it, so the table stays as printed.
