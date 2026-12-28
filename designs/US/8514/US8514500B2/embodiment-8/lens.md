# Miniature camera lens, 5 elements, 4.26 mm, f/2.75

- lens: US8514500B2/embodiment-8
- source: US8514500B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 2.75
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.26 mm at f/2.75, with a half field of
33.6 degrees.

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
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.49369 | 0.56 | 1.592 / 60.6 | element 1, asphere |
| 2 | 37.5513 | -0.012 | air | asphere |
| 3 | infinity | 0.086 | air | stop |
| 4 | -58.8184 | 0.25 | 1.607 / 26.6 | element 2, asphere |
| 5 | 4.9718 | 0.706 | air | asphere |
| 6 | -0.74187 | 0.25 | 1.607 / 26.6 | element 3, asphere |
| 7 | -0.93147 | 0.05 | air | asphere |
| 8 | 1.41689 | 0.316 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.20181 | 0.21 | air | asphere |
| 10 | 9.9462 | 1.374 | 1.544 / 55.9 | element 5, asphere |
| 11 | -19.2033 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.427 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.10249 | 8.64953E-03 | -4.5647E-02 | -2.20451E-02 | -1.48256E-01 | 1.09294E-01 | -1.52973E-01 | 1.1381E-01 |
| 2 | -22.464 | -1.96124E-01 | 3.07096E-02 | 7.7199E-02 | -6.50753E-02 | -3.31857E-02 | -1.28632E-01 | 1.85593E-01 |
| 4 | -30 | -5.93298E-02 | 2.25694E-01 | 8.1029E-02 | -4.46236E-02 | -8.71238E-03 | 7.83397E-02 | -2.18273E-02 |
| 5 | -27.7746 | 1.4407E-01 | 1.34095E-01 | 1.25619E-01 | -3.29946E-01 | 3.37086E-01 | 2.66104E-01 | -9.75215E-02 |
| 6 | -3.8895 | -4.54819E-01 | 4.33678E-01 | 3.74901E-02 | -1.42277E-01 | -2.02543E-01 | 5.33194E-01 | -5.05168E-01 |
| 7 | -1.87495 | -3.80369E-02 | 1.99072E-02 | 1.34153E-01 | 6.72133E-02 | -6.89385E-02 | -6.72356E-02 | 4.11256E-02 |
| 8 | -12.878 | -1.21169E-01 | 2.18559E-02 | -7.09891E-03 | 1.66974E-03 | 2.51729E-04 | -4.02165E-05 | 0 |
| 9 | -6.56852 | -8.30683E-02 | 2.41619E-02 | -7.49646E-03 | 1.19788E-03 | 6.21551E-05 | -6.33717E-05 | 0 |
| 10 | -1 | -1.4764E-02 | 5.16576E-03 | -5.12809E-04 | -6.61207E-05 | 6.83026E-07 | 0 | 0 |
| 11 | -1 | -1.98343E-02 | -1.46449E-03 | 8.80855E-04 | -1.88074E-05 | -9.90989E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.61 | mm | 0.0209 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.54 | mm | 0.0603 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.96 | mm | 0.0957 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -30.17 | mm | 0.241 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.25 | mm | 0.098 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
