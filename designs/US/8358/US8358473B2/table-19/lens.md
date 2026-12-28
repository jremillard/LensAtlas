# Miniature camera lens, 4 elements, 3.42 mm, f/2.87

- lens: US8358473B2/table-19
- source: US8358473B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 2.87
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.42 mm at f/2.87, with a half field of
33.3 degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.26715 | 0.494 | 1.544 / 55.9 | element 1, asphere |
| 2 | 12.1239 | 0.04 | air | asphere |
| 3 | infinity | 0.001 | air | stop |
| 4 | 2.33805 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.21684 | 0.577 | air | asphere |
| 6 | -2.11996 | 0.509 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.0169 | 0.49 | air | asphere |
| 8 | 1.29986 | 0.667 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.22278 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0458604 | 2.6353E-02 | 5.69786E-02 | -3.60552E-02 | 1.38319E-01 | 0 | 0 |
| 2 | -90 | 1.54046E-02 | 2.5159E-01 | -5.39697E-01 | 3.58142E-01 | 0 | 0 |
| 4 | -29.9746 | 1.09842E-01 | -2.97333E-01 | 4.12053E-01 | -8.61873E-01 | 0 | 0 |
| 5 | 1.55375 | -2.46683E-01 | 1.40807E-01 | -5.6907E-01 | 4.48754E-01 | -1.15754E+00 | 0 |
| 6 | -2.16341 | -2.62391E-01 | 1.40768E-01 | -3.21112E-01 | 1.49153E-01 | 4.25407E-01 | 0 |
| 7 | -0.0000000000000000582157 | -4.17918E-01 | 4.8233E-01 | -5.21093E-01 | 2.44507E-01 | 0 | 0 |
| 8 | -4.97536 | -2.30419E-01 | 1.06331E-01 | -2.15663E-02 | 3.50709E-04 | 6.87662E-04 | -8.5928E-05 |
| 9 | -3.7739 | -1.531E-01 | 6.70517E-02 | -2.53109E-02 | 6.37677E-03 | -9.9247E-04 | 7.57729E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.42 | mm | 0.0137 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.25 | mm | 0.034 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 27.82 | mm | 0.223 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.15 | mm | 0.153 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
