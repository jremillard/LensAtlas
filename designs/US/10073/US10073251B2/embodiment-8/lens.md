# Miniature camera lens, 6 elements, 3.51 mm, f/2.05

- lens: US10073251B2/embodiment-8
- source: US10073251B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 2.05
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.51 mm at f/2.05, with a half field of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.086 | air | stop |
| 2 | 2.871 | 0.484 | 1.61 / 57.9 | element 1, asphere |
| 3 | -11.621 | 0.057 | air | asphere |
| 4 | -21.272 | 0.2 | 1.671 / 19.5 | element 2, asphere |
| 5 | 77.898 | 0.522 | air | asphere |
| 6 | 190.603 | 0.245 | 1.671 / 19.5 | element 3, asphere |
| 7 | 5.506 | 0.066 | air | asphere |
| 8 | -8.805 | 0.877 | 1.544 / 55.9 | element 4, asphere |
| 9 | -4.721 | 0.032 | air | asphere |
| 10 | 1.842 | 0.388 | 1.544 / 55.9 | element 5, asphere |
| 11 | 11.571 | 0.518 | air | asphere |
| 12 | 1.863 | 0.37 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.91 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.4094 | -2.644E-02 | -1.726E-02 | -5.1293E-02 | 7.2763E-02 | -4.6398E-02 | -4.7593E-03 | 0 |
| 3 | 46.894 | -1.4218E-01 | 2.3701E-01 | -2.8125E-01 | 1.4577E-01 | -8.1082E-02 | 1.7923E-02 | 0 |
| 4 | 17.948 | -1.7111E-01 | 4.0891E-01 | -4.9269E-01 | 2.2359E-01 | -6.7685E-02 | -3.5625E-02 | 0 |
| 5 | -90 | -1.1567E-01 | 1.6032E-01 | -2.036E-01 | 4.5728E-02 | -1.3027E-02 | 0 | 0 |
| 6 | 90 | -3.3149E-01 | 1.15E-01 | 4.036E-02 | -1.9002E-02 | 0 | 0 | 0 |
| 7 | 13.906 | -2.5562E-01 | 6.6032E-02 | 1.7449E-01 | -2.9576E-01 | 2.6339E-01 | -1.1528E-01 | 1.8698E-02 |
| 8 | -46.719 | 3.9652E-02 | 9.4841E-04 | -4.0234E-02 | 3.2568E-02 | -7.1785E-03 | 0 | 0 |
| 9 | 6.9324 | -3.119E-01 | 4.1072E-01 | -3.2277E-01 | 1.5704E-01 | -4.5028E-02 | 5.9616E-03 | 0 |
| 10 | -13.25 | 1.3878E-01 | -1.5304E-01 | 6.2262E-02 | -1.6259E-02 | 1.1439E-03 | 1.925E-04 | 0 |
| 11 | 10.275 | 3.4791E-01 | -4.2095E-01 | 2.6229E-01 | -1.0612E-01 | 2.6145E-02 | -3.4465E-03 | 1.8441E-04 |
| 12 | -0.46558 | -3.6756E-01 | 2.012E-01 | -1.0463E-01 | 4.025E-02 | -9.4249E-03 | 1.2022E-03 | -6.5139E-05 |
| 13 | -3.2789 | -1.8072E-01 | 1.0831E-01 | -4.71E-02 | 1.3186E-02 | -2.1851E-03 | 1.9357E-04 | -7.0721E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.82 | mm | 0.0306 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -24.89 | mm | 0.199 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.46 | mm | 0.0677 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.41 | mm | 0.139 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.97 | mm | 0.0318 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.79 | mm | 0.0303 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
