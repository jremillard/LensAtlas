# Miniature camera lens, 5 elements, 5.14 mm, f/2.68

- lens: US10578838B2/embodiment-6
- source: US10578838B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.14
- f_number: 2.68
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.14 mm at f/2.68, with a half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.398 | air | stop |
| 2 | 1.371 | 0.604 | 1.545 / 56 | element 1, asphere |
| 3 | 16.603 | 0.175 | air | asphere |
| 4 | -5.788 | 0.24 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.46 | 0.138 | air | asphere |
| 6 | infinity | 0.081 | air |  |
| 7 | 8.345 | 0.464 | 1.66 / 20.4 | element 3, asphere |
| 8 | -13.642 | 0.281 | air | asphere |
| 9 | -2.433 | 0.31 | 1.614 / 26 | element 4, asphere |
| 10 | -2.646 | 1.185 | air | asphere |
| 11 | -7.886 | 0.429 | 1.544 / 56 | element 5, asphere |
| 12 | 3.732 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20812 | 1.2495E-02 | 1.4591E-02 | -1.9011E-02 | 2.7664E-02 | 0 | 0 | 0 |
| 3 | -98.386 | -9.839E-03 | -1.4241E-04 | 9.8055E-02 | -8.3643E-02 | 0 | 0 | 0 |
| 4 | 26.937 | 1.5224E-02 | 2.3389E-01 | -1.9196E-01 | 0 | 0 | 0 | 0 |
| 5 | 21.955 | -5.6507E-02 | 3.4543E-01 | -2.2855E-01 | 0 | 0 | 0 | 0 |
| 7 | -3.04 | -1.9569E-01 | 1.4675E-01 | -6.2571E-02 | 0 | 0 | 0 | 0 |
| 8 | 12.284 | -2.0164E-01 | 1.4233E-02 | -3.6194E-02 | 0 | 0 | 0 | 0 |
| 9 | 0.17585 | -1.2508E-01 | 8.4626E-02 | -1.2865E-01 | 1.3941E-02 | 0 | 0 | 0 |
| 10 | -21.162 | -1.2702E-01 | 2.556E-01 | -1.8394E-01 | 6.5049E-02 | -9.5018E-03 | 0 | 0 |
| 11 | 1.5219 | -1.8255E-01 | 1.2692E-01 | -5.1987E-02 | 1.3142E-02 | -1.8468E-03 | 1.2315E-04 | -2.3788E-06 |
| 12 | -46.613 | -1.1119E-01 | 5.3147E-02 | -1.8335E-02 | 3.8481E-03 | -4.5722E-04 | 2.1118E-05 | 4.4807E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0206 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.78 | mm | 0.0302 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.91 | mm | 0.0633 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -111.08 | mm | 0.889 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
