# Miniature camera lens, 6 elements, 4.56 mm, f/2

- lens: US9195030B2/embodiment-2
- source: US9195030B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.56
- f_number: 2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
4.56 mm at f/2, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.389 | air | stop |
| 2 | 1.826 | 0.405 | 1.57 / 55 | element 1, asphere |
| 3 | 2.111 | 0.265 | air | asphere |
| 4 | 2.11 | 0.426 | 1.57 / 55 | element 2, asphere |
| 5 | 4.965 | 0.147 | air | asphere |
| 6 | -42.126 | 0.337 | 1.57 / 55 | element 3, asphere |
| 7 | -3.022 | 0.139 | air | asphere |
| 8 | -1.684 | 0.95 | 1.634 / 23.8 | element 4, asphere |
| 9 | -5.737 | 0.1 | air | asphere |
| 10 | infinity | 0.108 | air |  |
| 11 | 2.332 | 0.702 | 1.57 / 55 | element 5, asphere |
| 12 | 5.083 | 1.088 | air | asphere |
| 13 | -88.865 | 0.38 | 1.57 / 55 | element 6, asphere |
| 14 | 2.91 | 0.4 | air | asphere |
| 15 | infinity | 0.2 | 1.517 / 64.2 |  |
| 16 | infinity | 0.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0199 | -3.106E-02 | -3.9546E-02 | 1.4344E-01 | -2.4413E-01 | 1.8452E-01 | -5.6147E-02 | 0 |
| 3 | 1.762 | -8.7636E-02 | 1.4706E-02 | 1.48E-02 | -8.1791E-02 | 8.0549E-02 | -3.6884E-02 | 0 |
| 4 | -5.7477 | -1.1602E-02 | -3.0102E-02 | -7.9607E-02 | 1.3782E-01 | -1.4968E-01 | 5.0279E-02 | 0 |
| 5 | -22.54 | -3.9747E-02 | -1.6955E-01 | 1.6231E-01 | -2.3068E-01 | 1.9594E-01 | -5.5149E-02 | 0 |
| 6 | -1 | -6.0692E-02 | -6.0499E-02 | -1.2476E-01 | 1.8222E-01 | -2.3536E-02 | -1.9976E-02 | 0 |
| 7 | -6.9286 | -4.2016E-02 | -6.8799E-02 | -6.6592E-04 | 1.3482E-01 | -1.1294E-01 | 2.9523E-02 | 0 |
| 8 | -0.62799 | 6.2454E-02 | -1.0901E-01 | 1.8206E-01 | -1.4656E-01 | 6.5998E-02 | -1.2241E-02 | 0 |
| 9 | -1.3294 | -7.3244E-02 | 1.0907E-01 | -7.7046E-02 | 4.0508E-02 | -1.1477E-02 | 1.2498E-03 | 0 |
| 11 | -15.541 | -2.0967E-03 | -1.5486E-02 | 9.2261E-03 | -2.3923E-03 | 1.6788E-04 | 3.4689E-05 | -5.2772E-06 |
| 12 | -50 | 2.2419E-02 | -2.6815E-02 | 1.2095E-02 | -3.0051E-03 | 4.1043E-04 | -2.8459E-05 | 7.0816E-07 |
| 13 | -1 | -1.3891E-01 | 7.1585E-02 | -2.6643E-02 | 6.2698E-03 | -8.5696E-04 | 6.1605E-05 | -1.7766E-06 |
| 14 | -15.485 | -7.4066E-02 | 3.2588E-02 | -1.03E-02 | 2.042E-03 | -2.5231E-04 | 1.7453E-05 | -5.0544E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.56 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.66 | mm | 0.125 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.11 | mm | 0.0489 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.69 | mm | 0.0455 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.13 | mm | 0.033 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.92 | mm | 0.0554 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
