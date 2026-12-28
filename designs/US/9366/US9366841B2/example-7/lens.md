# Miniature camera lens, 6 elements, 3.56 mm, f/2

- lens: US9366841B2/example-7
- source: US9366841B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.56 mm at f/2, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.155 | air | stop |
| 2 | 2.076 | 0.544 | 1.6097 / 57.7 | element 1, asphere |
| 3 | -15.344 | 0.054 | air | asphere |
| 4 | 2.269 | 0.323 | 1.6355 / 24 | element 2, asphere |
| 5 | 1.18 | 0.34 | air | asphere |
| 6 | 3.444 | 0.498 | 1.535 / 56.1 | element 3, asphere |
| 7 | -109.703 | 0.284 | air | asphere |
| 8 | -1.169 | 0.32 | 1.6355 / 24 | element 4, asphere |
| 9 | -1.888 | 0.034 | air | asphere |
| 10 | 1.917 | 0.586 | 1.535 / 56.1 | element 5, asphere |
| 11 | -1.425 | 0.148 | air | asphere |
| 12 | -1.525 | 0.368 | 1.535 / 56.1 | element 6, asphere |
| 13 | 2.025 | 0.3 | air | asphere |
| 14 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.566E-02 | 2.088E-02 | -3.718E-01 | 9.77E-01 | -1.079E+00 | 4.256E-01 | 0 |
| 3 | 0 | -3.948E-02 | 2.914E-01 | -6.289E-01 | 7.026E-01 | -5.161E-01 | 1.882E-01 | 0 |
| 4 | -28.66 | 4.139E-02 | 2.968E-02 | 6.667E-02 | -4.295E-01 | 6.176E-01 | -4.948E-01 | 2.024E-01 |
| 5 | -3.892 | -4.57E-02 | 1.407E-01 | -8.084E-02 | 1.056E-01 | -1.748E-01 | -1.205E-02 | 1.09E-01 |
| 6 | 0 | -1.483E-01 | -6.069E-03 | -4.182E-02 | 1.155E-01 | 2.803E-02 | -1.337E-02 | -1.763E-02 |
| 7 | 0 | -8.94E-02 | 1.846E-02 | -2.639E-01 | 1.313E-01 | 1.293E-01 | -2.445E-02 | -2.722E-02 |
| 8 | 0 | 4.686E-01 | -3.065E-01 | 5.616E-02 | 8.099E-02 | 8.334E-03 | -1.51E-02 | 0 |
| 9 | -0.3524 | -1.793E-02 | 1.294E-01 | -2.717E-02 | -2.416E-02 | 8.365E-03 | 0 | 0 |
| 10 | -15.08 | -9.813E-02 | 6.558E-02 | -5.815E-02 | -1.595E-03 | 1.065E-02 | -3.598E-03 | 0 |
| 11 | -15.85 | 1.326E-01 | -6.64E-02 | -4.585E-03 | 4.563E-03 | 6.051E-04 | -3.576E-04 | 0 |
| 12 | -17.56 | -4.052E-03 | 6.89E-03 | 1.628E-04 | -4.026E-04 | -2.141E-05 | 4.016E-05 | -5.913E-06 |
| 13 | -16.96 | -6.286E-02 | 1.292E-02 | -3.637E-03 | 7.523E-05 | 1.65E-04 | 4.066E-06 | -4.436E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.25 | mm | 0.05 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.63 | mm | 0.013 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.57 | mm | 0.0126 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
