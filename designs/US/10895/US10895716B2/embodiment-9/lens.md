# Infrared lens, 6 elements, 1.68 mm, f/2.24

- lens: US10895716B2/embodiment-9
- source: US10895716B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.68
- f_number: 2.24
- half_field_deg: 75
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 6
elements and 12 aspheric surfaces. The focal length is 1.68 mm at f/2.24, with a half field of 75
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.77 | 0.515 | 1.594 / 26 | element 1, asphere |
| 2 | 1.713 | 0.593 | air | asphere |
| 3 | 2.633 | 0.424 | 1.649 / 18.4 | element 2, asphere |
| 4 | 2.353 | 0.391 | air | asphere |
| 5 | infinity | -0.064 | air | stop |
| 6 | 2.72 | 0.794 | 1.594 / 26 | element 3, asphere |
| 7 | -3.084 | 0.081 | air | asphere |
| 8 | 2.374 | 0.851 | 1.55 / 58 | element 4, asphere |
| 9 | -0.982 | 0.065 | air | asphere |
| 10 | -0.657 | 0.437 | 1.649 / 18.4 | element 5, asphere |
| 11 | -2.81 | 0.016 | air | asphere |
| 12 | infinity | 0.348 | air |  |
| 13 | 1.055 | 0.542 | 1.649 / 18.4 | element 6, asphere |
| 14 | 1.336 | 0.6 | air | asphere |
| 15 | infinity | 0.145 | 1.508 / 64.2 |  |
| 16 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.6927 | 1.0283E-01 | -4.6942E-02 | 1.8342E-02 | -4.854E-03 | 7.8906E-04 | -7.1711E-05 | 2.8761E-06 |
| 2 | 0.68798 | 6.4023E-02 | -2.3238E-03 | 1.557E-01 | -4.0974E-01 | 5.2302E-01 | -2.8424E-01 | 4.7388E-02 |
| 3 | -3.2967 | -3.5044E-02 | 1.4503E-01 | -1.0477E-01 | -1.3183E-02 | -5.3801E-03 | 1.1758E-02 | 0 |
| 4 | -2.0743 | 1.3011E-01 | 5.2304E-01 | -1.5043E+00 | 4.7934E+00 | -8.7912E+00 | 7.9986E+00 | 0 |
| 6 | 13.169 | -8.111E-03 | -1.6987E-01 | 4.4627E-01 | -1.0195E+00 | 0 | 0 | 0 |
| 7 | -4.8748 | -7.2605E-01 | 1.6545E+00 | -3.2146E+00 | 3.9908E+00 | -1.8218E+00 | 0 | 0 |
| 8 | -73.511 | -1.8143E-01 | -7.5056E-01 | 3.0578E+00 | -6.8206E+00 | 7.5952E+00 | -3.161E+00 | 0 |
| 9 | -0.95087 | 4.1435E-01 | -2.772E+00 | 6.8933E+00 | -9.1535E+00 | 6.4833E+00 | -2.238E+00 | 3.0895E-01 |
| 10 | -0.89051 | 9.2614E-01 | -2.9142E+00 | 7.6849E+00 | -1.2201E+01 | 1.1135E+01 | -5.4739E+00 | 1.1279E+00 |
| 11 | -2.6151 | -1.1083E-01 | 7.3626E-01 | -1.0174E+00 | 7.3931E-01 | -3.1141E-01 | 7.1868E-02 | -7.0387E-03 |
| 13 | -5.3987 | -3.5819E-02 | -1.9192E-02 | 6.6012E-03 | -2.0373E-03 | 1.5226E-03 | -5.3671E-04 | 8.191E-05 |
| 14 | -5.4528 | 2.8106E-02 | -6.233E-02 | 3.5502E-02 | -1.1981E-02 | 2.5478E-03 | -3.3579E-04 | 2.4817E-05 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 13 | -4.6453E-06 |
| 14 | -7.7255E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.68 | mm | 0.00672 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.32 | mm | 0.0186 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -83.98 | mm | 0.672 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.39 | mm | 0.0111 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.44 | mm | 0.0115 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
