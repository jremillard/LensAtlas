# Miniature camera lens, 6 elements, 4.65 mm, f/1.72

- lens: US10520705B2/embodiment-3
- source: US10520705B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 1.72
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.65 mm at f/1.72, with a half field of 40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.57 | air | stop |
| 2 | 1.709 | 0.823 | 1.545 / 56.1 | element 1, asphere |
| 3 | 10.136 | 0.097 | air | asphere |
| 4 | 133.814 | 0.243 | 1.66 / 20.4 | element 2, asphere |
| 5 | 5.365 | 0.241 | air | asphere |
| 6 | infinity | 0.159 | air |  |
| 7 | 9.656 | 0.324 | 1.614 / 26 | element 3, asphere |
| 8 | 6.528 | 0.19 | air | asphere |
| 9 | 58.971 | 0.265 | 1.614 / 26 | element 4, asphere |
| 10 | -58.176 | 0.475 | air | asphere |
| 11 | 4.196 | 0.661 | 1.544 / 56 | element 5, asphere |
| 12 | -9.519 | 0.411 | air | asphere |
| 13 | 7.774 | 0.377 | 1.534 / 55.9 | element 6, asphere |
| 14 | 1.584 | 0.4 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.559 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.41641 | -4.4888E-03 | 4.7031E-02 | -7.2644E-02 | 6.0189E-02 | -2.4473E-02 | 2.9938E-03 | 0 |
| 3 | 0 | -5.2877E-02 | 5.9565E-02 | -4.6739E-02 | 1.8085E-02 | -3.6047E-03 | 0 | 0 |
| 4 | 27.712 | -5.3337E-02 | 1.4076E-01 | -1.0352E-01 | 3.4256E-02 | 4.5176E-03 | -2.4229E-03 | 0 |
| 5 | 6.5756 | -1.6821E-02 | 1.2598E-01 | -1.3086E-01 | 1.406E-01 | -1.0546E-01 | 4.3727E-02 | 0 |
| 7 | 48.086 | -1.4028E-01 | 1.2888E-01 | -2.7529E-01 | 2.9901E-01 | -1.9404E-01 | 5.641E-02 | 0 |
| 8 | 9.0631 | -1.6269E-01 | 1.4324E-01 | -1.7124E-01 | 9.8495E-02 | -4.1195E-02 | 1.1353E-02 | 0 |
| 9 | 60 | -1.7583E-01 | 3.7559E-02 | 1.8449E-01 | -2.4866E-01 | 1.2818E-01 | -2.4761E-02 | 0 |
| 10 | -32.317 | -1.7032E-01 | 6.6567E-02 | 1.9387E-02 | -3.7782E-03 | -9.6822E-03 | 4.281E-03 | -5.3139E-04 |
| 11 | -0.34038 | -1.0584E-02 | -5.3928E-02 | 4.4015E-02 | -2.0163E-02 | 4.9902E-03 | -5.8486E-04 | 1.3689E-05 |
| 12 | -71.308 | 7.7969E-02 | -9.8597E-02 | 6.4646E-02 | -2.592E-02 | 6.4803E-03 | -1.0067E-03 | 9.2524E-05 |
| 13 | -18.363 | -2.3864E-01 | 1.0005E-01 | -1.6435E-02 | 3.9421E-05 | 3.8069E-04 | -5.5434E-05 | 3.2113E-06 |
| 14 | -7.0975 | -1.4081E-01 | 6.2793E-02 | -1.7855E-02 | 3.343E-03 | -4.3543E-04 | 3.9745E-05 | -2.3939E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 3.0324E-06 | -1.9732E-07 |
| 12 | -4.4534E-06 | 8.1349E-08 |
| 13 | -5.5618E-08 | -8.7213E-10 |
| 14 | 8.4449E-08 | -1.3288E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.65 | mm | 0.0292 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.48 | mm | 0.0678 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -34.18 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 47.76 | mm | 0.382 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.45 | mm | 0.0436 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.81 | mm | 0.0305 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
