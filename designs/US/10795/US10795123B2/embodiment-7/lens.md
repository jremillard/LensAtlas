# Wide-angle lens, 6 elements, 0.9 mm, f/1.8

- lens: US10795123B2/embodiment-7
- source: US10795123B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.9
- f_number: 1.8
- half_field_deg: 74.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 8 aspheric surfaces. The focal
length is 0.9 mm at f/1.8, with a half field of 74.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 74.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.058 | 1.314 | 1.697 / 55.5 | element 1 |
| 2 | 5.014 | 1.697 | air |  |
| 3 | 122.533 | 2.3 | 1.544 / 55.9 | element 2, asphere |
| 4 | 2.675 | 2.903 | air | asphere |
| 5 | -30.093 | 3.5 | 1.639 / 23.5 | element 3, asphere |
| 6 | -4.936 | 1.417 | air | asphere |
| 7 | infinity | 0.096 | air | stop |
| 8 | 4.009 | 3.116 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.638 | 0.03 | 1.485 / 53.2 | element 5, asphere |
| 10 | -0.632 | 0.721 | 1.639 / 23.5 | element 6, asphere |
| 11 | -1.542 | 1.006 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.2 |  |
| 13 | infinity | 0.722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 95 | 3.0251E-02 | -5.1484E-03 | 7.5624E-04 | -7.4074E-05 | 4.5088E-06 | -1.5814E-07 | 2.3991E-09 |
| 4 | -0.67187 | 2.7259E-02 | -2.285E-03 | -3.7441E-04 | 4.0406E-05 | -8.2585E-07 | 0 | 0 |
| 5 | 90.572 | -2.8772E-03 | 4.6693E-04 | -3.4262E-05 | 4.1041E-06 | 0 | 0 | 0 |
| 6 | -3.9119 | 1.9575E-03 | -3.2521E-05 | 1.0155E-04 | -8.9056E-06 | 0 | 0 | 0 |
| 8 | -1.4776 | 1.2825E-02 | -4.3925E-03 | 5.1428E-03 | -1.9056E-03 | 0 | 0 | 0 |
| 9 | -0.81925 | -1.6137E-01 | 5.0348E-01 | -2.338E-01 | -1.1178E-02 | 2.5476E-02 | 0 | 0 |
| 10 | -0.86276 | 1.1662E-02 | 1.3034E-01 | -3.3085E-02 | -1.7839E-02 | 9.3746E-03 | 0 | 0 |
| 11 | -2.9676 | -1.1507E-02 | 5.9592E-03 | -9.9863E-05 | -2.6353E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.29 | mm | 0.0663 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.06 | mm | 0.0405 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.77 | mm | 0.0702 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.32 | mm | 0.0106 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.43 | mm | 0.0194 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
