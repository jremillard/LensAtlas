# Wide-angle lens, 5 elements, 1.16 mm, f/2.05

- lens: US9335514B2/embodiment-7
- source: US9335514B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.16
- f_number: 2.05
- half_field_deg: 45.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 1.16 mm at f/2.05, with a half field of 45.2 degrees.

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
- Half field: 45.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.659 | 0.963 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.736 | 0.558 | air | asphere |
| 3 | infinity | -0.009 | air | stop |
| 4 | 2.341 | 0.454 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.801 | 0.03 | air | asphere |
| 6 | 95.088 | 0.18 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.345 | 0.045 | air | asphere |
| 8 | 30.529 | 0.699 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.547 | 0.03 | air | asphere |
| 10 | 1.042 | 0.28 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.425 | 0.35 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 8.8097E-02 | 2.6028E-02 | -7.4141E-02 | 8.3869E-02 | -4.9627E-02 | 1.5442E-02 | -1.9323E-03 |
| 2 | -11.256 | 5.6624E-01 | 3.9573E+00 | -4.3872E+01 | 3.1122E+02 | -1.1931E+03 | 2.3957E+03 | -1.9231E+03 |
| 4 | -16.814 | -3.6208E-01 | 1.1092E+01 | -4.1122E+02 | 6.968E+03 | -7.2348E+04 | 4.1046E+05 | -9.9874E+05 |
| 5 | -4.3632 | -3.0417E+00 | 2.541E+01 | -3.427E+02 | 3.1205E+03 | -1.8067E+04 | 5.7379E+04 | -7.7151E+04 |
| 6 | 90 | -3.2291E+00 | 1.897E+01 | -1.7589E+02 | 1.1035E+03 | -4.6013E+03 | 1.1289E+04 | -1.1553E+04 |
| 7 | -6.7059 | -6.563E-01 | -1.4319E+00 | 5.3514E+00 | -5.1623E+00 | 3.4471E+00 | 1.9622E+01 | -4.3642E+01 |
| 8 | -90 | 9.5232E-01 | -6.5404E+00 | 9.22E+00 | 4.8478E+01 | -1.8747E+02 | 2.5119E+02 | -1.2404E+02 |
| 9 | -5.1796 | -2.2364E+00 | 1.1115E+01 | -4.2047E+01 | 9.3292E+01 | -1.016E+02 | 3.7597E+01 | 1.3189E+01 |
| 10 | -17.559 | -9.6711E-01 | 5.7235E-01 | -1.9766E+00 | 7.0676E+00 | -1.0758E+01 | 4.2714E+00 | 2.3031E+00 |
| 11 | -3.9706 | -9.2167E-01 | 1.6666E+00 | -2.7246E+00 | 3.3649E+00 | -2.8179E+00 | 1.3576E+00 | -2.7877E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.16 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.38 | mm | 0.027 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.16 | mm | 0.00928 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.14 | mm | 0.0171 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.37 | mm | 0.011 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
