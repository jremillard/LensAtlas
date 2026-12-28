# Miniature camera lens, 6 elements, 6.07 mm, f/2.4

- lens: US9857559B2/embodiment-3
- source: US9857559B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.07
- f_number: 2.4
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.07 mm at f/2.4, with a half field of 22 degrees.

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
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.481 | air | stop |
| 2 | 1.861 | 0.704 | 1.544 / 55.9 | element 1, asphere |
| 3 | 9.374 | 0.062 | air | asphere |
| 4 | 9.904 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.773 | 0.405 | air | asphere |
| 6 | 2.924 | 0.606 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.893 | 0.69 | air | asphere |
| 8 | 662.205 | 0.256 | 1.64 / 23.3 | element 4, asphere |
| 9 | -39.348 | 0.11 | air | asphere |
| 10 | 1.535 | 0.342 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.381 | 1.376 | air | asphere |
| 12 | -10.997 | 0.449 | 1.544 / 55.9 | element 6, asphere |
| 13 | 15.281 | 0.3 | air | asphere |
| 14 | infinity | 0.285 | 1.517 / 64.2 |  |
| 15 | infinity | 0.356 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.22333 | -4.4841E-04 | -7.8204E-03 | 1.9163E-02 | -2.5934E-02 | 1.6056E-02 | -4.425E-03 |
| 3 | -1 | -4.008E-02 | 7.0544E-02 | -2.0424E-02 | -4.6911E-02 | 4.1157E-02 | -1.0395E-02 |
| 4 | 49.704 | -1.1481E-01 | 1.815E-01 | -1.1074E-01 | -2.2582E-03 | 3.3399E-02 | -1.0292E-02 |
| 5 | -11.69 | -3.2068E-02 | 1.1619E-01 | -7.0774E-02 | 2.0078E-02 | 7.01E-03 | -9.6895E-04 |
| 6 | -0.029767 | -7.6879E-02 | 1.2464E-02 | -4.2649E-03 | 1.1291E-02 | -1.2367E-02 | 5.0173E-03 |
| 7 | -5.3252 | -4.3387E-02 | -2.2171E-02 | 1.5203E-02 | -4.9124E-04 | -5.6099E-03 | 2.4788E-03 |
| 8 | -50 | 1.4352E-01 | -2.0305E-01 | 1.6955E-01 | -1E-01 | 3.4502E-02 | -4.5652E-03 |
| 9 | -14.079 | 7.6047E-02 | -9.8651E-02 | 5.8988E-02 | -2.2166E-02 | 4.3706E-03 | 3.3138E-04 |
| 10 | -4.3881 | -1.4369E-01 | 1.3565E-02 | -1.3275E-02 | 8.0197E-03 | -1.8793E-03 | -2.6672E-04 |
| 11 | -3.3508 | -9.8487E-02 | 7.7099E-03 | 1.1459E-02 | -5.3996E-03 | 9.5782E-04 | -4.3261E-05 |
| 12 | -1 | -6.7196E-02 | 1.3477E-02 | -1.4277E-03 | 1.7355E-05 | 3.9541E-05 | -3.7683E-06 |
| 13 | -50 | -7.1444E-02 | 1.0519E-02 | -1.4535E-03 | 1.1041E-04 | 6.5097E-08 | -1.4125E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.07 | mm | 0.0243 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.13 | mm | 0.033 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.68 | mm | 0.141 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 58.06 | mm | 0.464 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -117.41 | mm | 0.939 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.68 | mm | 0.0934 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -116.312): very weak lens (-117), the rounded radii
  and index give -116.3.
