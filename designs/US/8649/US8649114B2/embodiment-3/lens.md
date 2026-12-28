# Miniature camera lens, 3 elements, 3.37 mm, f/2.7

- lens: US8649114B2/embodiment-3
- source: US8649114B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.37
- f_number: 2.7
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging optical lens system".
It has 3 elements and 6 aspheric surfaces. The focal length is 3.37 mm at f/2.7, with a half field
of 30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.129 | air | stop |
| 2 | 1.102 | 0.497 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.791 | 0.05 | air | asphere |
| 4 | infinity | 0.455 | 1.65 / 21.4 | element 2, asphere |
| 5 | 5.606 | 0.641 | air | asphere |
| 6 | -15.728 | 0.978 | 1.535 / 56.3 | element 3, asphere |
| 7 | 3.361 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.426 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.5292 | -3.5138E-02 | 1.9728E-01 | -8.9011E-01 | 3.3395E-01 | 1.4696E+00 | -3.0373E+00 |
| 3 | 2.0807 | -7.5721E-01 | 7.3452E-01 | 9.9777E-01 | -2.0375E+00 | -1.8619E+00 | 4.5169E+00 |
| 4 | -1 | -6.5971E-01 | 1.2953E+00 | -3.0731E-01 | 1.5392E+00 | -4.5889E+00 | 4.4162E+00 |
| 5 | -0.2267 | -4.4717E-02 | 6.2326E-01 | 1.9986E-01 | -1.137E+00 | 1.1281E+00 | 3.7208E+00 |
| 6 | -1 | -3.2612E-01 | -3.0635E-01 | 5.2922E-01 | 1.0125E-01 | -2.4415E+00 | 1.6963E+00 |
| 7 | -20 | -1.0437E-01 | 1.1741E-02 | -1.5998E-02 | 1.2904E-02 | -7.0524E-03 | 1.2383E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.63 | mm | 0.069 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.09 | mm | 0.0407 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
