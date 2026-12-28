# Miniature camera lens, 5 elements, 2.27 mm, f/1.9

- lens: US8780466B2/embodiment-3
- source: US8780466B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.27
- f_number: 1.9
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.27 mm at f/1.9, with a
half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.119 | air | stop |
| 2 | 1.312 | 0.347 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.987 | 0.149 | air | asphere |
| 4 | 1.344 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.036 | 0.113 | air | asphere |
| 6 | 2.406 | 0.558 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.341 | 0.256 | air | asphere |
| 8 | -0.422 | 0.25 | 1.65 / 21.4 | element 4, asphere |
| 9 | -0.679 | 0.035 | air | asphere |
| 10 | 0.897 | 0.622 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.979 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.245 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.59685 | -3.502E-02 | 3.2699E-01 | -1.8024E+00 | 4.2452E+00 | -5.113E+00 | 8.5519E-02 | 0 |
| 3 | -26.575 | -1.2829E-01 | -2.2267E-01 | -2.8161E-01 | -1.0349E+00 | 3.3679E-01 | -1.2268E-01 | 0 |
| 4 | -10.065 | -6.6255E-01 | -2.0085E-01 | 1.1688E+00 | -6.0381E+00 | 5.4587E+00 | 7.8495E-02 | 0 |
| 5 | -5.2251 | -6.5151E-01 | 3.1007E-01 | -6.3567E-01 | -5.3805E-01 | 1.0391E+00 | -5.2648E-02 | 0 |
| 6 | -30 | -1.3572E-01 | -4.684E-01 | -2.758E-01 | 7.5199E-01 | -1.6673E+00 | 2.7147E+00 | -1.818E+00 |
| 7 | 0.0051869 | -1.8615E-01 | -5.9111E-03 | -7.2257E-01 | 4.6829E-01 | 2.4506E+00 | -2.6152E+00 | 0 |
| 8 | -2.6042 | -3.6192E-01 | -5.6489E-01 | 1.3368E+00 | -1.5508E+00 | 1.0714E+00 | 2.2683E+00 | -2.7472E+00 |
| 9 | -0.77889 | 5.0633E-01 | -5.7362E-01 | 2.9015E-01 | 3.2078E-01 | -2.0292E-01 | -2.7269E-01 | 3.4281E-01 |
| 10 | -7.8716 | -2.3041E-01 | 2.6385E-02 | -6.7356E-02 | 2.791E-02 | 1.6369E-02 | 2.1168E-02 | -1.362E-02 |
| 11 | -5.2251 | -1.1015E-01 | 1.9859E-02 | -1.645E-02 | 1.1938E-02 | -5.4095E-03 | 1.1409E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.27 | mm | 0.00908 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.01 | mm | 0.0481 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.65 | mm | 0.0772 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.67 | mm | 0.0134 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.79 | mm | 0.0223 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.49 | mm | 0.0439 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
