# Miniature camera lens, 5 elements, 3.9 mm, f/2.9

- lens: US8284291B2/embodiment-6
- source: US8284291B2
- example: Embodiment 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.9
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.9 mm at f/2.9, with a
half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.56357 | 0.469 | 1.543 / 56.5 | element 1, asphere |
| 3 | -21.93906 | 0.172 | air | asphere |
| 4 | -16.34116 | 0.29 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.46676 | 0.332 | air | asphere |
| 6 | 17.16726 | 0.29 | 1.634 / 23.8 | element 3, asphere |
| 7 | 24.04366 | 0.299 | air | asphere |
| 8 | -2.88229 | 0.802 | 1.543 / 56.5 | element 4, asphere |
| 9 | -1.01336 | 0.379 | air | asphere |
| 10 | -3.05045 | 0.521 | 1.543 / 56.5 | element 5, asphere |
| 11 | 1.76739 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -8.29756 | 2.33696E-01 | -3.42168E-01 | 3.4165E-01 | -3.73908E-01 | 1.88023E-02 | -1.58604E-02 |
| 3 | -1 | -7.3656E-02 | -5.71297E-02 | 3.04855E-02 | -2.86502E-02 | -3.24937E-01 | 1.07379E-01 |
| 4 | -1 | 5.7209E-03 | 6.34244E-02 | 3.37777E-01 | -1.11438E+00 | 1.4225E+00 | -7.16391E-01 |
| 5 | -7.12689 | 2.4128E-02 | 1.62705E-01 | 6.9824E-02 | -3.35739E-01 | 4.47504E-01 | -1.6743E-01 |
| 6 | 99.597 | -2.19943E-01 | -1.49831E-01 | 5.0289E-01 | -4.94133E-01 | 2.67222E-01 | 0 |
| 7 | -1 | -1.48427E-01 | -9.42244E-02 | 1.87799E-01 | -4.94518E-02 | 3.59743E-03 | 0 |
| 8 | 4.22712 | 1.74931E-02 | 8.14274E-02 | -2.17904E-01 | 2.9833E-01 | -1.69648E-01 | 3.58441E-02 |
| 9 | -3.49452 | -1.19094E-01 | 1.57133E-01 | -1.26899E-01 | 6.61563E-02 | -1.66679E-02 | 1.18348E-03 |
| 10 | -5.68596 | -2.13969E-03 | -2.98291E-02 | 1.14989E-02 | -8.5691E-04 | -1.8472E-04 | 2.35571E-05 |
| 11 | -11.7232 | -5.13849E-02 | 1.58461E-02 | -6.47203E-03 | 1.64553E-03 | -2.32008E-04 | 1.33017E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.7 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.37 | mm | 0.043 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 93.15 | mm | 0.745 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.98 | mm | 0.0158 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
