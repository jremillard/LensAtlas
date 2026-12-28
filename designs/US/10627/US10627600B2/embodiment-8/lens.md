# Miniature camera lens, 7 elements, 4 mm, f/1.68

- lens: US10627600B2/embodiment-8
- source: US10627600B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.68
- half_field_deg: 44.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 4 mm at f/1.68, with a half field of 44.8 degrees.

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
- Half field: 44.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.04 | 0.175 | 1.614 / 26 | element 1, asphere |
| 2 | 3.788 | -0.002 | air | asphere |
| 3 | infinity | 0.237 | air | stop |
| 4 | 3.761 | 0.671 | 1.544 / 56 | element 2, asphere |
| 5 | -3.049 | 0.018 | air | asphere |
| 6 | 3.848 | 0.285 | 1.639 / 23.2 | element 3, asphere |
| 7 | 2.01 | 0.798 | air | asphere |
| 8 | 8.279 | 0.2 | 1.669 / 19.5 | element 4, asphere |
| 9 | 4.264 | 0.143 | air | asphere |
| 10 | -7.603 | 0.777 | 1.544 / 56 | element 5, asphere |
| 11 | -1.438 | 0.01 | air | asphere |
| 12 | 4.512 | 0.579 | 1.566 / 37.4 | element 6, asphere |
| 13 | 2.412 | 0.662 | air | asphere |
| 14 | 5.215 | 0.331 | 1.544 / 56 | element 7, asphere |
| 15 | 1.641 | 0.5 | air | asphere |
| 16 | infinity | 0.08 | 1.517 / 64.2 |  |
| 17 | infinity | 0.243 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -14.446 | -8.0094E-02 | -4.4445E-02 | 3.421E-02 | -5.8821E-04 | -2.3488E-03 | 0 | 0 |
| 2 | -27.001 | -5.2229E-02 | -1.0085E-01 | 1.0305E-01 | -3.3936E-02 | 3.9765E-03 | 0 | 0 |
| 4 | 4.907 | -4.5638E-03 | -4.8049E-02 | 3.7247E-02 | -1.1029E-02 | 1.8266E-04 | 0 | 0 |
| 5 | -28.712 | -7.1682E-02 | 2.9158E-02 | -1.7712E-02 | 8.4948E-03 | -1.9424E-03 | 0 | 0 |
| 6 | 3.0934 | -1.0077E-01 | 3.5324E-03 | 1.9291E-02 | -1.3264E-02 | 2.9749E-03 | 0 | 0 |
| 7 | 0.2158 | -1.484E-01 | 8.4141E-02 | -6.1118E-02 | 2.9305E-02 | -8.8624E-03 | 1.1207E-03 | 0 |
| 8 | 23.149 | -1.3034E-01 | 6.3647E-02 | -6.3149E-02 | 3.7971E-02 | -1.4059E-02 | 2.2734E-03 | 0 |
| 9 | 1.0937 | -1.9594E-01 | 1.5678E-01 | -1.2079E-01 | 5.7319E-02 | -1.6002E-02 | 2.0063E-03 | 0 |
| 10 | -9.2686 | -1.2924E-01 | 1.9629E-01 | -1.5437E-01 | 7.445E-02 | -2.0954E-02 | 3.2127E-03 | -2.1201E-04 |
| 11 | -1.0032 | 4.262E-02 | -1.6439E-02 | 7.1495E-03 | -5.9939E-03 | 4.5914E-03 | -1.2499E-03 | 1.0936E-04 |
| 12 | -55.195 | 8.2733E-02 | -1.0249E-01 | 5.5305E-02 | -2.0459E-02 | 4.9302E-03 | -7.2635E-04 | 4.8473E-05 |
| 13 | -0.46645 | -5.9411E-02 | -4.9103E-03 | 4.3102E-03 | -1.2724E-03 | 2.0483E-04 | -1.6169E-05 | 4.6913E-07 |
| 14 | -1.7607 | -1.7923E-01 | 4.8389E-02 | -5.4427E-03 | 1.8574E-04 | 1.6226E-05 | -1.6776E-06 | 4.3599E-08 |
| 15 | -6.1983 | -9.1098E-02 | 2.4806E-02 | -3.2818E-03 | 2.159E-04 | -5.6505E-06 | -3.1175E-08 | 2.5149E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -134.02 | mm | 1.07 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.01 | mm | 0.0561 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.41 | mm | 0.107 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.17 | mm | 0.0814 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.55 | mm | 0.0364 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
