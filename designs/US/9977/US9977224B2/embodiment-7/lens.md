# Miniature camera lens, 6 elements, 5.87 mm, f/1.45

- lens: US9977224B2/embodiment-7
- source: US9977224B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.87
- f_number: 1.45
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.87 mm at f/1.45, with a half field of 23.4 degrees.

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
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.298 | 1.8 | 1.535 / 55.8 | element 1, asphere |
| 2 | -4.989 | 0.135 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | -3.19 | 0.239 | 1.66 / 20.4 | element 2, asphere |
| 5 | -6.892 | 0.033 | air | asphere |
| 6 | 8.213 | 0.418 | 1.535 / 55.8 | element 3, asphere |
| 7 | 3.719 | 0.95 | air | asphere |
| 8 | 71.522 | 0.428 | 1.639 / 23.3 | element 4, asphere |
| 9 | -14.975 | 0.052 | air | asphere |
| 10 | -4.094 | 0.386 | 1.583 / 30.2 | element 5, asphere |
| 11 | 6.333 | 0.05 | air | asphere |
| 12 | 3.871 | 1.175 | 1.639 / 23.3 | element 6, asphere |
| 13 | 6.18 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.4348 | 1.1686E-02 | -1.3727E-03 | 9.4671E-04 | -2.8743E-04 | 1.2894E-05 | 0 | 0 |
| 2 | 4.5883 | 9.0062E-02 | -5.4982E-02 | 1.9638E-02 | -3.6635E-03 | 2.9011E-04 | 0 | 0 |
| 4 | -8.4535 | 2.4532E-01 | -2.0935E-01 | 9.4525E-02 | -2.0241E-02 | 1.6875E-03 | 0 | 0 |
| 5 | 18.586 | 3.6569E-01 | -2.3257E-01 | 2.4508E-02 | 3.8432E-02 | -9.6868E-03 | 0 | 0 |
| 6 | -73.764 | 1.9073E-01 | -6.0886E-02 | -8.5385E-02 | 7.5586E-02 | -1.5883E-02 | 0 | 0 |
| 7 | -25.767 | 3.5774E-02 | 1.9839E-02 | -4.7988E-02 | 2.7582E-02 | -6.1284E-03 | 0 | 0 |
| 8 | -90 | -1.0849E-01 | 8.9753E-02 | -1.7743E-01 | 1.5057E-01 | -8.4192E-02 | 2.0751E-02 | 0 |
| 9 | -90 | -2.886E-01 | 3.1155E-01 | -3.3495E-01 | 2.5458E-01 | -1.1325E-01 | 2.1213E-02 | 0 |
| 10 | -11.289 | -1.95E-01 | 2.2713E-01 | -2.2484E-01 | 1.7454E-01 | -7.7825E-02 | 1.3541E-02 | 0 |
| 11 | 4.3508 | -4.4463E-02 | 1.2179E-02 | 2.9818E-03 | -6.4288E-03 | 2.2137E-03 | -2.501E-04 | 0 |
| 12 | -38.6 | -4.6507E-02 | -2.2174E-02 | 5.059E-02 | -3.437E-02 | 1.169E-02 | -1.9837E-03 | 1.3282E-04 |
| 13 | 5.357 | -4.8517E-02 | 4.0813E-03 | 1.2076E-03 | -8.2087E-04 | 1.7149E-04 | -1.1399E-05 | -2.065E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.87 | mm | 0.0235 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.24 | mm | 0.0739 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.13 | mm | 0.105 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.42 | mm | 0.155 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.53 | mm | 0.108 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
