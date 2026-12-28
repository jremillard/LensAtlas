# Miniature camera lens, 6 elements, 4.1 mm, f/2.23

- lens: US9235032B1/embodiment-4
- source: US9235032B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.23
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens,
image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.1 mm at f/2.23, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.802 | 0.599 | 1.544 / 55.9 | element 1, asphere |
| 3 | 63.272 | 0.079 | air | asphere |
| 4 | 10.636 | 0.26 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.835 | 0.39 | air | asphere |
| 6 | 42.116 | 0.634 | 1.53 / 55.8 | element 3, asphere |
| 7 | -5.81 | 0.513 | air | asphere |
| 8 | -2.5 | 0.493 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.138 | 0.05 | air | asphere |
| 10 | -795.102 | 0.468 | 1.64 / 23.3 | element 5, asphere |
| 11 | 5.1 | 0.373 | air | asphere |
| 12 | -65.272 | 0.349 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.804 | 0.451 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.152 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.33 | 7.5295E-02 | -2.4113E-02 | 2.088E-02 | -1.4488E-02 | 6.1751E-03 | -9.1015E-03 | 0 |
| 3 | 3 | -5.1554E-02 | 1.2633E-01 | -1.5546E-01 | 4.8445E-02 | 5.5942E-04 | -4.8953E-03 | 0 |
| 4 | -10 | -9.3982E-02 | 2.7671E-01 | -5.1866E-01 | 7.4558E-01 | -8.0721E-01 | 4.9731E-01 | -1.2E-01 |
| 5 | -15 | 2.3639E-02 | 1.2516E-01 | -1.8275E-01 | 1.2566E-01 | 2.3339E-02 | -8.6177E-02 | 4.12E-02 |
| 6 | -2.651 | -8.0014E-02 | -1.7872E-02 | -2.3902E-02 | 2.7444E-02 | -4.2157E-02 | 1.2372E-02 | 0 |
| 7 | -4.4133 | -8.4321E-02 | -2.6297E-03 | -2.2052E-02 | 6.2031E-03 | 1.6543E-03 | -1.7542E-03 | 0 |
| 8 | 1.4219 | -3.9723E-02 | 7.7409E-03 | 2.959E-02 | -6.9957E-03 | -5.1424E-04 | 4.8839E-05 | 0 |
| 9 | -0.7155 | 1.2452E-01 | -9.4675E-02 | 8.6501E-02 | -2.6996E-02 | 2.5781E-03 | 1.0965E-05 | 0 |
| 10 | -10 | -1.4716E-02 | -1.1982E-02 | 5.533E-03 | -2.4008E-03 | 7.0378E-05 | 5.0728E-05 | 0 |
| 11 | -100 | -2.7489E-02 | 1.2534E-04 | 4.5764E-04 | -2.3139E-04 | 2.4342E-05 | 1.0069E-06 | 0 |
| 12 | -10 | -1.4935E-01 | 8.9802E-02 | -4.1648E-02 | 1.3389E-02 | -2.5547E-03 | 2.5813E-04 | -1.0941E-05 |
| 13 | -7.8954 | -8.5966E-02 | 4.785E-02 | -2.0437E-02 | 6.0805E-03 | -1.2202E-03 | 1.5392E-04 | -1.0816E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | 3.165E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.12 | mm | 0.049 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.68 | mm | 0.0774 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.92 | mm | 0.0634 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.31 | mm | 0.0265 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
