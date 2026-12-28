# Miniature camera lens, 5 elements, 3.7 mm, f/2.25

- lens: US8488259B2/embodiment-7
- source: US8488259B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.25
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.7 mm at f/2.25, with a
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
| 1 | 1.53135 | 0.559 | 1.544 / 55.9 | element 1, asphere |
| 2 | 25.8866 | 0.004 | air | asphere |
| 3 | infinity | 0.057 | air | stop |
| 4 | -100 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.52 | 0.174 | air | asphere |
| 6 | infinity | 0.319 | air |  |
| 7 | -10.1774 | 0.367 | 1.64 / 23.3 | element 3, asphere |
| 8 | 11.9494 | -0.132 | air | asphere |
| 9 | infinity | 0.291 | air |  |
| 10 | -3.5071 | 0.975 | 1.544 / 55.9 | element 4, asphere |
| 11 | -0.74518 | -0.776 | air | asphere |
| 12 | infinity | 0.49 | air |  |
| 13 | infinity | 0.39 | air |  |
| 14 | -17.0981 | 0.546 | 1.535 / 56.3 | element 5, asphere |
| 15 | 0.96343 | 0.7 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.481 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.47745 | 2.19345E-01 | -1.96197E-01 | 1.84797E-01 | -1.99344E-01 | 9.27057E-02 | -4.4918E-02 |
| 2 | 90 | -6.6734E-02 | 4.80483E-03 | -1.84225E-02 | -6.03488E-02 | 2.24736E-01 | -2.05938E-01 |
| 4 | 90 | -1.4191E-02 | 4.02661E-02 | 2.81143E-01 | -5.57615E-01 | 6.69383E-01 | -2.88256E-01 |
| 5 | 8.33765 | 2.23247E-02 | 5.41823E-02 | 2.07552E-01 | -4.0476E-01 | 5.02901E-01 | -1.11149E-01 |
| 7 | 11.0378 | -2.17124E-01 | -2.6226E-01 | 6.13446E-01 | -9.80478E-01 | 6.14746E-01 | 0 |
| 8 | -29.8595 | -1.47541E-01 | -2.83837E-02 | 6.67102E-02 | -2.1426E-02 | 4.48859E-03 | 0 |
| 10 | 5.63325 | -3.60539E-02 | 9.22171E-02 | -1.76507E-01 | 2.43177E-01 | -1.43132E-01 | 3.13783E-02 |
| 11 | -3.15342 | -1.80446E-01 | 1.36599E-01 | -1.1075E-01 | 5.66854E-02 | -1.25499E-02 | 1.16121E-03 |
| 14 | 31.4405 | -1.2569E-02 | -2.36257E-02 | 9.80499E-03 | -6.97103E-04 | -1.35387E-04 | 1.66192E-05 |
| 15 | -7.38948 | -5.42532E-02 | 1.73468E-02 | -5.9991E-03 | 1.32391E-03 | -1.56745E-04 | 7.65567E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.17 | mm | 0.0654 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.54 | mm | 0.0683 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.69 | mm | 0.0135 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
