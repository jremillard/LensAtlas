# Miniature camera lens, 6 elements, 4.28 mm, f/1.89

- lens: US10310229B2/embodiment-8
- source: US10310229B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 1.89
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.28 mm at f/1.89, with a half field of 36.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.795 | 0.265 | 1.583 / 30.2 | element 1, asphere |
| 2 | 1.418 | 0.035 | air | asphere |
| 3 | 1.309 | 0.758 | 1.544 / 55.9 | element 2, asphere |
| 4 | 122.525 | 0.026 | air | asphere |
| 5 | infinity | 0.035 | air | stop |
| 6 | 19.595 | 0.2 | 1.65 / 21.5 | element 3, asphere |
| 7 | 3.297 | 0.381 | air | asphere |
| 8 | 6.972 | 0.29 | 1.671 / 19.3 | element 4, asphere |
| 9 | 13.421 | 0.494 | air | asphere |
| 10 | -8.62 | 0.316 | 1.639 / 23.3 | element 5, asphere |
| 11 | 170.268 | 0.188 | air | asphere |
| 12 | 2.882 | 1.164 | 1.534 / 55.9 | element 6, asphere |
| 13 | 2.241 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.22911 | -3.2655E-02 | 6.805E-03 | -3.8921E-02 | 3.9149E-02 | -1.6275E-02 | 2.4824E-03 | 0 |
| 2 | -1.1972 | -7.2102E-02 | -5.717E-02 | 6.3257E-02 | 1.2398E-02 | -2.7242E-02 | 7.285E-03 | 0 |
| 3 | -1.1414 | -2.4477E-02 | -2.9979E-02 | 5.9378E-02 | -4.5797E-03 | -9.3001E-03 | 5.3822E-06 | 0 |
| 4 | -89.099 | -2.5372E-02 | 1.2543E-01 | -2.7533E-01 | 3.1034E-01 | -1.7889E-01 | 4.0746E-02 | 0 |
| 6 | -90 | -9.2332E-02 | 2.8132E-01 | -4.4445E-01 | 4.9906E-01 | -3.1222E-01 | 8.4554E-02 | 0 |
| 7 | -20.766 | 9.0069E-05 | 2.0766E-01 | -4.3049E-01 | 7.8811E-01 | -7.6371E-01 | 3.147E-01 | 0 |
| 8 | -77.796 | -5.0373E-02 | -5.5653E-02 | 1.5263E-01 | -2.9563E-01 | 3.0878E-01 | -1.4333E-01 | 1.7736E-02 |
| 9 | 20 | -4.923E-02 | -6.9216E-02 | 1.4149E-01 | -1.8699E-01 | 1.3184E-01 | -3.4294E-02 | 0 |
| 10 | -1 | -6.1646E-02 | -4.3724E-02 | 2.8016E-01 | -7.6215E-01 | 8.7646E-01 | -4.9892E-01 | 1.104E-01 |
| 11 | -1 | -2.9593E-01 | 4.6579E-01 | -5.683E-01 | 4.2609E-01 | -1.9677E-01 | 4.8853E-02 | -4.7857E-03 |
| 12 | -49.38 | -1.713E-01 | 9.1456E-02 | -2.8773E-02 | 5.8887E-03 | -7.9978E-04 | 7.4563E-05 | -3.8441E-06 |
| 13 | -6.4901 | -5.637E-02 | 1.8515E-02 | -4.7948E-03 | 7.5961E-04 | -6.9875E-05 | 2.7436E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.65 | mm | 0.125 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.43 | mm | 0.0194 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.12 | mm | 0.049 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.24 | mm | 0.17 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.84 | mm | 0.103 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -51.25 | mm | 0.41 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
