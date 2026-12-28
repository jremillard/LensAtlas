# Miniature camera lens, 5 elements, 2.15 mm, f/2

- lens: US8780466B2/embodiment-2
- source: US8780466B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.15
- f_number: 2
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.15 mm at f/2, with a half
field of 34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.459 | 0.354 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.352 | 0.021 | air | asphere |
| 3 | infinity | 0.155 | air | stop |
| 4 | 1.505 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.083 | 0.175 | air | asphere |
| 6 | 39.531 | 0.565 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.828 | 0.179 | air | asphere |
| 8 | -0.405 | 0.27 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.7 | 0.05 | air | asphere |
| 10 | 0.675 | 0.413 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.697 | 0.45 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.62192 | -2.9742E-02 | 2.6533E-01 | -1.5283E+00 | 3.853E+00 | -5.5945E+00 | 8.5519E-02 | 0 |
| 2 | -20 | -4.8158E-01 | 7.1396E-01 | -3.2923E-01 | -6.6338E+00 | 1.1145E+01 | -1.2268E-01 | 0 |
| 4 | -16.062 | -7.1867E-01 | -4.9176E-01 | 1.1025E+00 | -1.4214E+00 | -3.5607E+00 | 7.8495E-02 | 0 |
| 5 | -4.4827 | -7.0118E-01 | 2.6721E-01 | 5.8664E-02 | -4.155E-01 | -2.5957E+00 | 1.2022E+00 | 0 |
| 6 | 3 | -2.2049E-01 | -2.2309E-01 | -6.9893E-01 | 1.4619E+00 | 1.9991E+00 | -5.5296E+00 | -1.818E+00 |
| 7 | -0.43019 | -4.1581E-02 | 6.2816E-02 | -6.2561E-01 | 4.4269E-01 | 2.2883E+00 | -1.438E+00 | 0 |
| 8 | -2.6255 | -3.7304E-01 | -2.9473E-01 | 1.2909E+00 | -1.7665E+00 | 7.5144E-01 | 2.1889E+00 | -1.332E+00 |
| 9 | -0.80209 | 5.3442E-01 | -5.82E-01 | 2.7485E-01 | 2.4143E-01 | -1.8962E-01 | -1.668E-01 | 2.5583E-01 |
| 10 | -4.5587 | -1.4983E-01 | -2.4688E-02 | -1.6952E-02 | 4.0204E-02 | -8.7455E-03 | -1.7185E-04 | 1.1246E-04 |
| 11 | -3.4835 | -1.3912E-01 | 1.7041E-02 | -1.3492E-02 | 1.2988E-02 | -8.0565E-03 | 2.4015E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.15 | mm | 0.0086 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.87 | mm | 0.031 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.58 | mm | 0.0606 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.16 | mm | 0.0413 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
