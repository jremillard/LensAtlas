# Miniature camera lens, 5 elements, 3.66 mm, f/2.25

- lens: US8488259B2/embodiment-6
- source: US8488259B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.25
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.66 mm at f/2.25, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.58201 | 0.558 | 1.544 / 55.9 | element 1, asphere |
| 2 | -34.0205 | -0.016 | air | asphere |
| 3 | infinity | 0.088 | air | stop |
| 4 | -6.8267 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 12.022 | 0.113 | air | asphere |
| 6 | infinity | 0.325 | air |  |
| 7 | 17.4224 | 0.251 | 1.634 / 23.8 | element 3, asphere |
| 8 | 5.1631 | -0.097 | air | asphere |
| 9 | infinity | 0.272 | air |  |
| 10 | -3.1234 | 1.1 | 1.544 / 55.9 | element 4, asphere |
| 11 | -0.72017 | -0.832 | air | asphere |
| 12 | infinity | 0.49 | air |  |
| 13 | infinity | 0.477 | air |  |
| 14 | -7.078 | 0.52 | 1.535 / 56.3 | element 5, asphere |
| 15 | 0.9521 | 0.7 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.475 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.4159 | 2.24196E-01 | -2.10766E-01 | 2.03709E-01 | -1.63913E-01 | 3.53173E-02 | -2.11641E-02 |
| 2 | -50 | -2.76654E-02 | 3.79862E-02 | -2.01048E-01 | 4.01105E-01 | -5.65373E-01 | 3.19794E-01 |
| 4 | 0.65572 | 2.49843E-02 | 2.98906E-02 | 2.54239E-01 | -9.6942E-01 | 1.4228E+00 | -7.00817E-01 |
| 5 | -100 | 1.94925E-02 | 5.60114E-05 | 1.97828E-01 | -4.81248E-01 | 4.59258E-01 | -1.09285E-01 |
| 7 | -1 | -3.48565E-01 | -2.0046E-01 | 2.78118E-01 | -4.80653E-01 | 3.49891E-01 | 0 |
| 8 | -40.1629 | -1.79262E-01 | -9.24211E-02 | 1.40353E-01 | -5.22881E-02 | 1.83068E-02 | 0 |
| 10 | 4.6323 | 4.87952E-02 | 8.22267E-02 | -2.18564E-01 | 2.9224E-01 | -1.70585E-01 | 3.77213E-02 |
| 11 | -3.30281 | -1.79299E-01 | 1.64501E-01 | -1.34551E-01 | 7.02856E-02 | -1.43067E-02 | 5.27624E-04 |
| 14 | -200 | -2.31404E-02 | -2.72262E-02 | 1.23435E-02 | -9.92883E-04 | -1.59757E-04 | 2.07976E-05 |
| 15 | -7.71612 | -5.87909E-02 | 1.96166E-02 | -7.2E-03 | 1.69827E-03 | -2.14918E-04 | 1.11382E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.83 | mm | 0.0546 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.67 | mm | 0.0934 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.54 | mm | 0.0123 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
