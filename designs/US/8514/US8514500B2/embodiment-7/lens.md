# Miniature camera lens, 5 elements, 4.22 mm, f/2.75

- lens: US8514500B2/embodiment-7
- source: US8514500B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 2.75
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.22 mm at f/2.75, with a half field of
33.7 degrees.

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
- Half field: 33.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.171 | air | stop |
| 2 | 1.47074 | 0.529 | 1.544 / 55.9 | element 1, asphere |
| 3 | 10.7878 | 0.086 | air | asphere |
| 4 | 5.8085 | 0.25 | 1.633 / 23.4 | element 2, asphere |
| 5 | 2.75497 | 0.867 | air | asphere |
| 6 | -0.62184 | 0.25 | 1.607 / 26.6 | element 3, asphere |
| 7 | -0.7228 | 0.05 | air | asphere |
| 8 | 1.81258 | 0.538 | 1.607 / 26.6 | element 4, asphere |
| 9 | 1.25513 | 0.21 | air | asphere |
| 10 | 4.8336 | 0.961 | 1.544 / 55.9 | element 5, asphere |
| 11 | -16.0514 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.971908 | 1.53409E-02 | -3.76255E-02 | -2.26692E-02 | -1.21122E-01 | 1.50059E-01 | -3.14268E-01 | 1.3217E-01 |
| 3 | -30 | -2.06785E-01 | 2.99966E-02 | 1.73427E-03 | -8.52723E-02 | 2.79397E-02 | -6.0368E-04 | -3.15113E-02 |
| 4 | -30 | -1.27517E-01 | 1.66972E-01 | 4.86869E-02 | -9.31641E-02 | 7.42927E-02 | 1.17166E-01 | -1.12348E-01 |
| 5 | -12.6973 | 1.16095E-01 | 7.78638E-02 | 1.75535E-01 | -2.93899E-01 | 2.185E-01 | 1.37678E-01 | -9.75434E-02 |
| 6 | -3.11005 | -5.65228E-01 | 4.19365E-01 | 3.82699E-02 | -1.3821E-01 | -2.17898E-01 | 6.07905E-01 | -4.80018E-01 |
| 7 | -1.81209 | -1.26575E-01 | -4.90818E-02 | 1.3168E-01 | 8.90732E-02 | -6.66118E-02 | -6.80577E-02 | 4.10189E-02 |
| 8 | -23.3857 | -7.14339E-02 | 3.42945E-02 | -1.38232E-02 | 7.78164E-04 | 4.34538E-04 | -2.81959E-05 | 0 |
| 9 | -9.34105 | -6.01583E-02 | 2.35845E-02 | -7.38674E-03 | 9.53477E-04 | 3.27806E-05 | -1.4137E-05 | 0 |
| 10 | -1 | -4.51513E-02 | 7.97086E-03 | -1.90417E-04 | -6.36456E-05 | 2.10497E-06 | 0 | 0 |
| 11 | -1 | -8.83935E-03 | -3.17886E-03 | 5.08075E-04 | 2.70302E-06 | -2.47236E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.07 | mm | 0.0246 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.55 | mm | 0.0684 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -113.84 | mm | 0.911 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.58 | mm | 0.0846 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.94 | mm | 0.0555 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
