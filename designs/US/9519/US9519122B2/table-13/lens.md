# Miniature camera lens, 6 elements, 4.8 mm, f/2.8

- lens: US9519122B2/table-13
- source: US9519122B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: 2.8
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system for
pickup". It has 6 elements and 12 aspheric surfaces. The focal length is 4.8 mm at f/2.8, with a
half field of 30.5 degrees.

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
| 1 | infinity | -0.1 | air | stop |
| 2 | 2.404 | 0.848 | 1.514 / 56.8 | element 1, asphere |
| 3 | -3.498 | 0.11 | air | asphere |
| 4 | -2787.212 | 0.436 | 1.607 / 26.6 | element 2, asphere |
| 5 | 2.439 | 0.394 | air | asphere |
| 6 | 304.487 | 0.307 | 1.614 / 25.6 | element 3, asphere |
| 7 | -52.037 | 0.605 | air | asphere |
| 8 | -3.001 | 0.563 | 1.53 / 55.8 | element 4, asphere |
| 9 | -2.705 | 0.07 | air | asphere |
| 10 | 2.132 | 0.466 | 1.53 / 55.8 | element 5, asphere |
| 11 | -22.727 | 0.27 | air | asphere |
| 12 | -11.232 | 0.42 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.632 | 0.7 | air | asphere |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.93372 | -8.0618E-03 | -1.2267E-02 | -3.5359E-03 | -1.4165E-02 | 0 | 0 |
| 3 | -15.625 | -3.5073E-02 | -4.8821E-02 | 6.9505E-03 | -2.4641E-04 | 0 | 0 |
| 4 | 61 | -1.3457E-02 | -4.3776E-02 | -8.4007E-03 | 2.8894E-02 | -3.5639E-03 | 0 |
| 5 | -2.5626 | -3.3257E-03 | 2.6953E-03 | -1.3309E-02 | 6.3194E-03 | 0 | 0 |
| 6 | -92 | -2.6719E-03 | 6.2888E-03 | 2.6201E-03 | -1.0786E-03 | 0 | 0 |
| 7 | -1 | 1.1841E-02 | -4.0568E-02 | 3.7213E-02 | -1.6924E-02 | 5.0552E-03 | 0 |
| 8 | -47.995 | 1.5333E-02 | -4.6319E-02 | 1.4746E-02 | -6.506E-03 | -6.7856E-05 | 0 |
| 9 | 0.87077 | -1.3264E-02 | 1.5193E-02 | -5.3305E-03 | -4.4241E-04 | 1.4751E-04 | 0 |
| 10 | -14.899 | -6.7366E-02 | 1.9374E-02 | -6.7676E-04 | -9.4968E-04 | 1.2432E-04 | 3.2246E-06 |
| 11 | -1 | -3.7931E-04 | 3.9602E-03 | -1.8353E-03 | 1.7089E-04 | 3.3377E-06 | 0 |
| 12 | -47 | -5.8189E-03 | 2.2423E-03 | -7.7337E-05 | -8.4954E-06 | -3.5128E-07 | -2.178E-08 |
| 13 | -5.8804 | -2.8743E-02 | 4.1995E-03 | -2.9756E-04 | -3.803E-06 | 2.045E-06 | -1.0926E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.01 | mm | 0.0321 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 72.38 | mm | 0.579 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 31.21 | mm | 0.25 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.66 | mm | 0.0213 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
