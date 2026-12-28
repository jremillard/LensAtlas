# Miniature camera lens, 5 elements, 4.78 mm, f/2.9

- lens: US8599498B2/table-7
- source: US8599498B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 2.9
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
taking". It has 5 elements and 10 aspheric surfaces. The focal length is 4.78 mm at f/2.9, with a
half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.369825 | 0.742 | 1.514 / 56.8 | element 1, asphere |
| 2 | -73.466279 | 0.07 | air | asphere |
| 3 | 1.585352 | 0.305 | 1.633 / 23.4 | element 2, asphere |
| 4 | 0.90589 | 0.344 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | -48.172733 | 1.068 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.690411 | 0.533 | air | asphere |
| 8 | 4.995464 | 0.355 | 1.633 / 23.4 | element 4, asphere |
| 9 | 4.658611 | 0.921 | air | asphere |
| 10 | -2.18128 | 0.366 | 1.535 / 56.3 | element 5, asphere |
| 11 | -9.03569 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.503382 | -7.79479E-03 | -6.55346E-03 | 1.78466E-03 | 1.48055E-04 | -2.96263E-04 | 0 | 0 |
| 2 | -98.5753 | 1.10056E-04 | 5.9345E-03 | -7.78095E-03 | 2.05751E-03 | -2.55197E-04 | 0 | 0 |
| 3 | -0.370371 | -8.15439E-02 | 6.1663E-02 | -4.08014E-02 | 5.69326E-03 | -7.69179E-03 | 0 | 0 |
| 4 | 0.0270016 | -1.68877E-01 | 2.41886E-02 | -2.15193E-02 | -8.01246E-02 | 8.10368E-02 | 0 | 0 |
| 6 | 98.5753 | -1.30604E-02 | -2.12854E-01 | 8.64194E-01 | -1.82552E+00 | 1.53268E+00 | 0 | 0 |
| 7 | -1.62802 | -1.4594E-01 | -2.4834E-02 | 6.84441E-02 | -1.06978E-01 | 2.67007E-02 | 0 | 0 |
| 8 | -73.8931 | -9.95861E-02 | -6.50342E-02 | 7.7815E-02 | -1.94907E-02 | -1.66671E-02 | 7.17302E-03 | 0 |
| 9 | 3.46857 | -9.92647E-02 | -3.12987E-02 | 7.16008E-02 | -4.42569E-02 | 1.24135E-02 | -1.31004E-03 | 0 |
| 10 | 0.168191 | -2.05305E-02 | -6.4037E-03 | 8.19318E-03 | -1.22946E-03 | 1.67017E-04 | 3.88966E-05 | -1.18201E-05 |
| 11 | 14.0256 | -6.57721E-02 | 5.92159E-03 | -8.80514E-04 | 1.42304E-04 | -5.50847E-05 | -7.72666E-06 | 6.61565E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.49 | mm | 0.0359 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.04 | mm | 0.0323 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.25 | mm | 0.026 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -184.53 | mm | 1.48 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.48 | mm | 0.0438 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
