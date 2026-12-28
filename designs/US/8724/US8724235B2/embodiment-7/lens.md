# Miniature camera lens, 3 elements, 1.99 mm, f/2.6

- lens: US8724235B2/embodiment-7
- source: US8724235B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.99
- f_number: 2.6
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Photographing lens system". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.99 mm at f/2.6, with a half field of
34.9 degrees.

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
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.417 | 0.482 | 1.544 / 55.9 | element 1, asphere |
| 2 | -0.93694 | -0.087 | air | asphere |
| 3 | infinity | 0.507 | air | stop |
| 4 | -0.50968 | 0.266 | 1.65 / 21.4 | element 2, asphere |
| 5 | -0.7359 | 0.198 | air | asphere |
| 6 | 1.39932 | 0.554 | 1.535 / 56.3 | element 3, asphere |
| 7 | 1.13143 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -50 | -5.56938E-01 | -1.79405E+00 | 4.28188E+00 | -2.09655E+01 | 2.02833E+01 | -1.3319E+02 | 3.62824E+01 |
| 2 | -1.96881 | -7.15717E-01 | 5.05666E-01 | -3.40098E+00 | 6.67002E+00 | -4.31657E-03 | -1.46201E-02 | -1.2963E-02 |
| 4 | -3.84047 | -1.30584E+00 | 6.71079E+00 | 2.67933E+01 | -1.70201E+02 | 2.33924E+02 | -4.51868E-03 | -7.38444E-02 |
| 5 | -2.21835 | -3.53436E-02 | -3.57928E-02 | 9.32129E+00 | 2.50918E+01 | -1.74577E+02 | 2.4234E+02 | -7.57803E+01 |
| 6 | -3.7241 | -9.51276E-01 | 1.06039E+00 | -7.55228E-01 | 5.54147E-01 | -7.41607E-02 | -3.09409E-01 | -6.56022E-01 |
| 7 | -3.03751 | -5.29213E-01 | 4.86785E-01 | -2.74492E-01 | 2.1823E-02 | 3.34304E-02 | 7.54967E-03 | -1.55608E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.99 | mm | 0.00796 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.47 | mm | 0.0118 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.75 | mm | 0.038 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -39.45 | mm | 0.316 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
