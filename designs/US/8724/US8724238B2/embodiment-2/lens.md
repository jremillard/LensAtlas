# Miniature camera lens, 5 elements, 3.3 mm, f/2.3

- lens: US8724238B2/embodiment-2
- source: US8724238B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.3
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Monofocal optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.3 mm at f/2.3, with a
half field of 32.4 degrees.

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
- Half field: 32.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.219 | air | stop |
| 2 | 1.218 | 0.559 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.87 | 0.187 | air | asphere |
| 4 | 4.239 | 0.269 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.59 | 0.174 | air | asphere |
| 6 | -9.101 | 0.42 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.797 | 0.133 | air | asphere |
| 8 | -0.759 | 0.353 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.955 | 0.502 | air | asphere |
| 10 | -1.178 | 0.468 | 1.544 / 55.9 | element 5, asphere |
| 11 | -100 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.20456 | -1.546E-02 | 1.6494E-01 | -5.1284E-01 | 8.9001E-01 | -4.8148E-01 | -2.5526E-01 | 0 |
| 3 | 0.88866 | -1.304E-01 | 2.0901E-03 | 1.0798E-01 | -8.3332E-01 | 4.1093E-01 | -5.8443E-01 | 0 |
| 4 | -19.948 | -6.3829E-01 | 3.5671E-01 | -1.1975E+00 | 1.0998E+00 | 4.5299E-01 | -1.2299E+00 | 0 |
| 5 | -0.7582 | -4.14E-01 | 4.0183E-01 | -4.0609E-01 | -2.6519E-01 | 9.4071E-01 | -1.2521E-01 | 0 |
| 6 | -1 | 1.3033E-03 | 4.181E-01 | -4.9192E-02 | -4.3002E-01 | -1.1977E+00 | 3.4584E+00 | -2.1947E+00 |
| 7 | -0.62686 | 6.8617E-01 | -1.5572E-01 | 1.6489E-01 | 3.0607E-01 | -3.9631E-01 | 1.3441E-01 | -9.6026E-02 |
| 8 | -2.1066 | 7.6756E-01 | -8.191E-01 | 8.5422E-01 | -6.5787E-01 | 1.3837E-01 | 1.8414E-01 | -1.2052E-01 |
| 9 | -1.0504 | 3.748E-01 | -2.0783E-01 | 1.7345E-01 | 4.4552E-02 | -8.1843E-02 | -4.4125E-02 | 3.3285E-02 |
| 10 | -4.2417 | -1.0517E-01 | 1.0374E-01 | -1.1506E-01 | 5.634E-02 | 2.9598E-02 | -2.9806E-02 | 6.1182E-03 |
| 11 | -1 | -3.9781E-02 | 2.3138E-02 | -2.9215E-02 | 1.3378E-02 | -1.6316E-03 | -5.7348E-04 | 1.5341E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.58 | mm | 0.0126 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.49 | mm | 0.156 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
