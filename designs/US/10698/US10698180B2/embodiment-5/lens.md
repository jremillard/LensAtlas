# Wide-angle lens, 7 elements, 1.19 mm, f/1.8

- lens: US10698180B2/embodiment-5
- source: US10698180B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.19
- f_number: 1.8
- half_field_deg: 74
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 7 elements and 10 aspheric surfaces. The focal
length is 1.19 mm at f/1.8, with a half field of 74 degrees.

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
- Half field: 74.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.584 | 1.25 | 1.569 / 56.1 | element 1 |
| 2 | 4.979 | 2.653 | air |  |
| 3 | 22.65 | 0.756 | 1.544 / 55.9 | element 2, asphere |
| 4 | 2.024 | 2.608 | air | asphere |
| 5 | -4.201 | 2.738 | 1.639 / 23.5 | element 3, asphere |
| 6 | -4.406 | 2.834 | air | asphere |
| 7 | infinity | -0.156 | air | stop |
| 8 | 5.5 | 1.205 | 1.582 / 30.2 | element 4, asphere |
| 9 | -6.96 | 0.521 | air | asphere |
| 10 | infinity | 0.199 | air |  |
| 11 | 7.796 | 1.082 | 1.639 / 23.5 | element 5, asphere |
| 12 | 0.811 | 0.03 | 1.485 / 53.2 | element 6, asphere |
| 13 | 0.719 | 3.38 | 1.544 / 55.9 | element 7, asphere |
| 14 | -2.446 | 0.8 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.565 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -9.2975 | 1.1185E-03 | -8.3316E-05 | 5.1278E-06 | -7.4638E-08 | 0 |
| 4 | -0.48668 | -1.4537E-02 | 3.4209E-04 | -1.301E-04 | 1.4429E-06 | 0 |
| 5 | -1.0277 | -8.1613E-03 | 1.2928E-03 | 1.5167E-05 | -9.288E-06 | 0 |
| 6 | -3.5576 | -6.9563E-04 | 4.9224E-04 | 3.895E-05 | -9.1898E-06 | 0 |
| 8 | 5.6129 | 1.7466E-02 | -8.2354E-04 | 1.599E-03 | -2.0754E-04 | 0 |
| 9 | -22.066 | 2.3588E-02 | 1.2991E-03 | 1.6374E-03 | 4.8659E-04 | 0 |
| 11 | 17.23 | -7.6045E-03 | -1.0148E-03 | 5.1728E-04 | -1.436E-04 | 0 |
| 12 | -1.1367 | -1.7334E-01 | 1.3702E-01 | -5.5361E-02 | 1.0652E-02 | -7.7598E-04 |
| 13 | -0.87358 | -4.6296E-01 | 3.4322E-01 | -1.4988E-01 | 3.0871E-02 | -2.6199E-03 |
| 14 | -1.5856 | 1.2594E-02 | -1.838E-03 | 1.269E-04 | -5.2033E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.19 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.4 | mm | 0.123 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 33.61 | mm | 0.269 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.47 | mm | 0.0438 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.51 | mm | 0.0121 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.64 | mm | 0.0131 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
