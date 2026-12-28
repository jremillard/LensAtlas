# Miniature camera lens, 4 elements, 9.07 mm, f/2.7

- lens: US10139594B2/embodiment-4
- source: US10139594B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.07
- f_number: 2.7
- half_field_deg: 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 9.07 mm at f/2.7, with a half field of 16.8 degrees.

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
- Half field: 16.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.054 | 0.896 | 1.515 / 56.5 | element 1, asphere |
| 2 | -10.438 | -0.175 | air | asphere |
| 3 | infinity | 0.245 | air | stop |
| 4 | -10.929 | 2.7 | 1.607 / 26.6 | element 2, asphere |
| 5 | 11.177 | 1.707 | air | asphere |
| 6 | 25.39 | 0.651 | 1.66 / 20.4 | element 3, asphere |
| 7 | -32.258 | 0.533 | air | asphere |
| 8 | -1.903 | 0.43 | 1.607 / 26.6 | element 4, asphere |
| 9 | -3.265 | 0.958 | air | asphere |
| 10 | infinity | 0.3 | 1.51 / 64.2 |  |
| 11 | infinity | 0.998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.3192 | -9.8849E-04 | 3.9763E-03 | -8.8399E-03 | 7.311E-03 | -3.592E-03 | 8.3063E-04 | -7.1313E-05 |
| 2 | 5.3544 | -3.4092E-03 | -2.9437E-03 | 1.1507E-03 | -8.3361E-04 | 3.1932E-04 | -3.9147E-05 | 0 |
| 4 | 25.481 | 4.7673E-03 | -1.4014E-04 | 5.829E-04 | -2.9761E-04 | 3.9248E-04 | -7.7933E-05 | 0 |
| 5 | 12.775 | 1.3879E-03 | 3.3014E-03 | -2.5224E-03 | 1.3061E-03 | -2.1653E-04 | 0 | 0 |
| 6 | -90 | -4.9379E-02 | 1.8272E-03 | -7.5672E-03 | 2.2661E-03 | -7.2849E-04 | 1.9312E-04 | 0 |
| 7 | 90 | -6.816E-02 | 1.7859E-02 | -6.0551E-03 | 1.1533E-03 | -9.1998E-05 | 1.2551E-05 | 0 |
| 8 | -0.81251 | -4.148E-02 | 9.5555E-02 | -5.1082E-02 | 1.5871E-02 | -2.9936E-03 | 3.1767E-04 | -1.448E-05 |
| 9 | -0.22018 | -6.7705E-03 | 4.9619E-02 | -2.5663E-02 | 6.8455E-03 | -1.0549E-03 | 8.8737E-05 | -3.095E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.07 | mm | 0.0363 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.7 | mm | 0.0696 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.62 | mm | 0.173 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.53 | mm | 0.0682 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
