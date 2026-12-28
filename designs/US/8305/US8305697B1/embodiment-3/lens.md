# Miniature camera lens, 5 elements, 4.42 mm, f/2.4

- lens: US8305697B1/embodiment-3
- source: US8305697B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.42
- f_number: 2.4
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.42 mm at f/2.4, with a
half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.315 | air | stop |
| 2 | 1.48942 | 0.599 | 1.535 / 56.3 | element 1, asphere |
| 3 | 8.3333 | 0.1 | air | asphere |
| 4 | 20.7772 | 0.25 | 1.633 / 23.4 | element 2, asphere |
| 5 | 4.7776 | 0.636 | air | asphere |
| 6 | -4.2878 | 0.475 | 1.614 / 25.6 | element 3, asphere |
| 7 | -48.7652 | 0.192 | air | asphere |
| 8 | -3.8629 | 0.808 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.95744 | 0.362 | air | asphere |
| 10 | -5.1323 | 0.486 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.7401 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.436 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.43316 | 2.09826E-01 | -1.23877E-01 | 1.04158E-01 | -6.93311E-02 | 5.89462E-02 | -3.75258E-02 |
| 3 | -50 | -6.82228E-02 | 9.00162E-02 | -1.49016E-01 | 1.92211E-01 | -1.37586E-01 | 2.53828E-02 |
| 4 | -90 | -1.12623E-01 | 1.05098E-01 | 1.57016E-01 | -3.85361E-01 | 3.53071E-01 | -1.17723E-01 |
| 5 | -20 | -2.75709E-02 | 1.59078E-01 | -1.67069E-01 | 4.38014E-01 | -5.71577E-01 | 3.34992E-01 |
| 6 | -15.7689 | -2.1997E-01 | -6.31672E-02 | 1.13046E-01 | -4.61643E-02 | 6.9955E-03 | 0 |
| 7 | 1 | -1.39385E-01 | -1.29604E-02 | 7.39867E-02 | -5.04693E-02 | 1.49014E-02 | 0 |
| 8 | 6.03172 | -5.62384E-02 | 1.5647E-01 | -1.70443E-01 | 1.31283E-01 | -6.49507E-02 | 2.04461E-02 |
| 9 | -2.87618 | -9.76664E-02 | 1.21991E-01 | -7.18762E-02 | 2.98528E-02 | -1.03365E-02 | 1.86022E-03 |
| 10 | 0.777251 | 7.95888E-02 | -4.6716E-02 | 1.04932E-02 | -5.29507E-04 | -1.07754E-04 | 2.79382E-05 |
| 11 | -10.2762 | -2.25045E-02 | 6.37743E-03 | -3.39644E-03 | 8.81307E-04 | -1.05585E-04 | 4.15334E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.42 | mm | 0.0177 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.86 | mm | 0.0789 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.69 | mm | 0.0615 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.39 | mm | 0.0191 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
