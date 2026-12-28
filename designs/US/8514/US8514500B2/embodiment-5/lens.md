# Miniature camera lens, 5 elements, 4.3 mm, f/2.7

- lens: US8514500B2/embodiment-5
- source: US8514500B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2.7
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.3 mm at f/2.7, with a half field of 33.5
degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.45597 | 0.557 | 1.544 / 55.9 | element 1, asphere |
| 2 | 67.6726 | -0.031 | air | asphere |
| 3 | infinity | 0.101 | air | stop |
| 4 | -70.6554 | 0.25 | 1.607 / 26.6 | element 2, asphere |
| 5 | 5.2804 | 0.762 | air | asphere |
| 6 | -0.70705 | 0.25 | 1.607 / 26.6 | element 3, asphere |
| 7 | -0.8963 | 0.05 | air | asphere |
| 8 | 1.45891 | 0.403 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.25508 | 0.21 | air | asphere |
| 10 | 9.8532 | 1.244 | 1.535 / 56.3 | element 5, asphere |
| 11 | -16.3399 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.474 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.03171 | 1.28379E-02 | -4.32973E-02 | -9.5509E-03 | -1.54379E-01 | 9.50216E-02 | -1.70697E-01 | 1.23391E-01 |
| 2 | -30 | -1.84331E-01 | 2.6284E-02 | 5.19834E-02 | -5.70948E-02 | -1.88567E-02 | -1.16027E-01 | 1.51574E-01 |
| 4 | 2 | -6.06882E-02 | 1.91746E-01 | 7.80026E-02 | -6.13299E-02 | 1.85947E-02 | 8.16199E-02 | -2.182E-02 |
| 5 | -43.7322 | 1.30378E-01 | 1.03269E-01 | 1.2513E-01 | -2.62965E-01 | 1.95358E-01 | 2.66116E-01 | -9.75142E-02 |
| 6 | -3.71154 | -4.91334E-01 | 4.15264E-01 | 7.68367E-02 | -1.17416E-01 | -2.73763E-01 | 6.35403E-01 | -5.05161E-01 |
| 7 | -1.67013 | -5.77987E-02 | 5.53077E-03 | 1.34293E-01 | 7.96803E-02 | -6.08277E-02 | -6.59074E-02 | 3.63124E-02 |
| 8 | -13.5873 | -1.10712E-01 | 2.40391E-02 | -7.81087E-03 | 1.01124E-03 | 1.77092E-04 | 7.84587E-06 | 0 |
| 9 | -6.17979 | -7.33291E-02 | 2.29828E-02 | -7.21344E-03 | 1.08855E-03 | 3.19339E-05 | -3.47206E-05 | 0 |
| 10 | -1 | -1.49206E-02 | 4.46832E-03 | -3.17673E-04 | -5.68749E-05 | -9.43226E-07 | 0 | 0 |
| 11 | -1 | -2.09256E-02 | -4.74255E-04 | 7.38416E-04 | -1.60642E-05 | -9.57023E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.08 | mm | 0.0646 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.01 | mm | 0.0881 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -54.44 | mm | 0.436 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.69 | mm | 0.0935 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
