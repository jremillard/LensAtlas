# Miniature camera lens, 5 elements, 3.08 mm, f/2.66

- lens: US8649115B2/embodiment-6
- source: US8649115B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.08
- f_number: 2.66
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.08 mm at f/2.66, with a half field
of 40.6 degrees.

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
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | stop |
| 2 | 5.974 | 0.448 | 1.535 / 56.3 | element 1, asphere |
| 3 | -1.914 | 0.107 | air | asphere |
| 4 | -9.517 | 0.283 | 1.65 / 21.4 | element 2, asphere |
| 5 | -17.18 | 0.348 | air | asphere |
| 6 | -2.338 | 0.24 | 1.65 / 21.4 | element 3, asphere |
| 7 | -13.63 | 0.11 | air | asphere |
| 8 | -15.553 | 1.138 | 1.514 / 56.8 | element 4, asphere |
| 9 | -0.684 | 0.178 | air | asphere |
| 10 | -67.567 | 0.414 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.703 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.254 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -41.759 | -1.3075E-01 | -1.3034E-01 | -2.061E-01 | -2.3026E-01 | 3.5256E-02 | -7.8809E-02 |
| 3 | -13.712 | -3.079E-01 | -1.0666E-01 | 1.9409E-01 | -2.3853E-01 | -2.9449E-01 | 1.4814E-01 |
| 4 | -34.318 | -1.0239E-02 | -4.1099E-01 | 5.8749E-01 | -9.5456E-01 | 1.2848E+00 | -3.2624E-01 |
| 5 | -1 | -7.438E-02 | -3.4313E-01 | 3.6668E-01 | -3.2468E-01 | 2.1951E-01 | 1.7411E-01 |
| 6 | -9.5988 | -1.4354E-01 | -7.2286E-02 | 3.8259E-02 | 3.9653E-01 | -2.5128E-01 | 0 |
| 7 | -9.7364 | 2.6119E-02 | -6.8925E-02 | 1.4874E-01 | -4.6764E-02 | -8.7201E-03 | 0 |
| 8 | -3.4086 | -1.9039E-02 | 1.2546E-01 | -2.3689E-01 | 2.6811E-01 | -1.3433E-01 | 2.4442E-02 |
| 9 | -3.5033 | -1.934E-01 | 2.1955E-01 | -1.6249E-01 | 6.295E-02 | 1.8491E-03 | -3.4449E-03 |
| 10 | -50 | -7.1273E-02 | 5.5718E-03 | -9.0045E-04 | 1.2268E-03 | 1.4068E-04 | -1.5125E-04 |
| 11 | -5.1537 | -7.4867E-02 | 2.8479E-02 | -9.3437E-03 | 1.7506E-03 | -1.7093E-04 | 5.924E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08 | mm | 0.0123 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.77 | mm | 0.0222 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -33.33 | mm | 0.267 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.36 | mm | 0.0109 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
