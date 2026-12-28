# Miniature camera lens, 5 elements, 3.03 mm, f/2.6

- lens: US8649115B2/embodiment-9
- source: US8649115B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.03
- f_number: 2.6
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.03 mm at f/2.6, with a half field
of 41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.991 | 0.337 | 1.544 / 55.9 | element 1, asphere |
| 2 | -3.628 | -0.053 | air | asphere |
| 3 | infinity | 0.283 | air | stop |
| 4 | -75.614 | 0.298 | 1.65 / 21.4 | element 2, asphere |
| 5 | -44.697 | 0.235 | air | asphere |
| 6 | -2.534 | 0.24 | 1.65 / 21.4 | element 3, asphere |
| 7 | 75.075 | 0.05 | air | asphere |
| 8 | 17.211 | 1.188 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.689 | 0.119 | air | asphere |
| 10 | 2.988 | 0.35 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.586 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.476 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | -9.4309E-02 | -1.537E-01 | 3.9108E-02 | -3.8976E-01 | 3.5257E-02 | -7.8809E-02 |
| 2 | -50 | -2.1428E-01 | -2.4932E-02 | -2.3695E-01 | 2.4173E-01 | -2.9449E-01 | 1.4813E-01 |
| 4 | -50 | 6.8379E-03 | -3.3997E-01 | 3.982E-01 | -9.8008E-01 | 1.2848E+00 | -3.2624E-01 |
| 5 | -1 | -6.6708E-03 | -3.8811E-01 | 3.2437E-01 | -3.7977E-01 | 2.1951E-01 | 1.7411E-01 |
| 6 | -16.622 | -1.429E-01 | -8.2356E-02 | 2.2952E-02 | 3.7445E-01 | -2.5229E-01 | 0 |
| 7 | -1 | 1.458E-02 | -7.6401E-02 | 1.4279E-01 | -4.7091E-02 | -1.1638E-02 | 0 |
| 8 | -50 | 2.2047E-03 | 1.1943E-01 | -2.4212E-01 | 2.6432E-01 | -1.381E-01 | 2.7635E-02 |
| 9 | -4.0898 | -2.0482E-01 | 2.2931E-01 | -1.5957E-01 | 6.3304E-02 | 1.5251E-03 | -3.9101E-03 |
| 10 | -35.511 | -1.0091E-01 | 7.4443E-03 | -1.1009E-04 | 7.2005E-04 | 1.2472E-04 | -8.0904E-05 |
| 11 | -4.2681 | -9.1866E-02 | 3.1013E-02 | -9.6271E-03 | 1.7555E-03 | -1.8274E-04 | 8.0828E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.55 | mm | 0.0284 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 167.63 | mm | 1.34 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.77 | mm | 0.0302 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.28 | mm | 0.0102 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.41 | mm | 0.0113 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
