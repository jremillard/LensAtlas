# Miniature camera lens, 5 elements, 2.84 mm, f/2.7

- lens: US8605368B2/embodiment-10
- source: US8605368B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.84
- f_number: 2.7
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.84 mm at f/2.7, with a
half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.035 | air | stop |
| 2 | 1.22079 | 0.587 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.5043 | 0.077 | air | asphere |
| 4 | -2.09984 | 0.16 | 1.64 / 23.3 | element 2, asphere |
| 5 | -47.3261 | 0.234 | air | asphere |
| 6 | -1.6434 | 0.226 | 1.583 / 30.2 | element 3, asphere |
| 7 | -1.38919 | 0.23 | air | asphere |
| 8 | -2.55319 | 0.314 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.37939 | 0.236 | air | asphere |
| 10 | 1.92629 | 0.299 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.69655 | 0.49 | air | asphere |
| 12 | infinity | 0.147 | 1.517 / 64.2 |  |
| 13 | infinity | 0.247 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.45145 | 6.69826E-02 | -8.25825E-02 | -1.95442E-01 | -3.48209E-01 | 0 | 0 | 0 |
| 3 | -29.5541 | -2.95653E-01 | -3.06119E-02 | -2.87976E-01 | 3.14311E-01 | 0 | 0 | 0 |
| 4 | 0.253165 | -3.86671E-02 | 1.16756E-01 | 2.84334E-01 | 0 | 0 | 0 | 0 |
| 5 | -90 | 2.15193E-02 | 1.48614E-01 | -8.65715E-02 | 0 | 0 | 0 | 0 |
| 6 | 0.802149 | -2.97349E-01 | 2.06754E-01 | 1.11101E+00 | -5.71789E-01 | 0 | 0 | 0 |
| 7 | 0.337781 | -9.36626E-02 | 2.74801E-01 | 2.33374E-01 | 8.38313E-01 | 0 | 0 | 0 |
| 8 | 0.0787664 | 5.61352E-01 | -1.18837E+00 | 1.38383E+00 | -1.40689E+00 | 5.32774E-01 | 0 | 0 |
| 9 | -10.3709 | 3.32988E-01 | -2.53826E-01 | 2.45149E-03 | -2.14373E-01 | 4.48525E-01 | -2.77684E-01 | 5.49272E-02 |
| 10 | -90 | -4.21703E-01 | 3.67457E-01 | -1.59375E-01 | 4.23725E-02 | -6.29482E-03 | -1.02976E-04 | 0 |
| 11 | -7.98384 | -2.47295E-01 | 1.56141E-01 | -7.84736E-02 | 2.07709E-02 | -2.16893E-03 | -8.15775E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.74 | mm | 0.0139 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.44 | mm | 0.0275 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.6 | mm | 0.0928 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.04 | mm | 0.0403 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.23 | mm | 0.0178 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
