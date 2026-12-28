# Miniature camera lens, 7 elements, 3.41 mm, f/2.4

- lens: US8736979B2/embodiment-10
- source: US8736979B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 2.4
- half_field_deg: 43.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly system".
It has 7 elements and 14 aspheric surfaces. The focal length is 3.41 mm at f/2.4, with a half field
of 43.7 degrees.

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
- Half field: 43.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.8829 | 0.257 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.0583 | 0.08 | air | asphere |
| 3 | 2.22264 | 0.378 | 1.544 / 55.9 | element 2, asphere |
| 4 | 5.9527 | 0.038 | air | asphere |
| 5 | infinity | 0.163 | air | stop |
| 6 | 1.8548 | 0.24 | 1.634 / 23.8 | element 3, asphere |
| 7 | 1.84992 | 0.218 | air | asphere |
| 8 | 11.2916 | 0.812 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.03011 | 0.229 | air | asphere |
| 10 | -0.77383 | 0.366 | 1.634 / 23.8 | element 5, asphere |
| 11 | -1.43124 | 0.03 | air | asphere |
| 12 | 3.4981 | 0.738 | 1.53 / 55.8 | element 6, asphere |
| 13 | -1.24773 | 0.11 | air | asphere |
| 14 | 20.9252 | 0.533 | 1.53 / 55.8 | element 7, asphere |
| 15 | 0.96413 | 0.7 | air | asphere |
| 16 | infinity | 0.15 | 1.516 / 64.1 |  |
| 17 | infinity | 0.525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.5795 | -1.15879E-02 | -1.15791E-03 | 8.36407E-03 | 1.03746E-02 | -3.15757E-03 | 0 |
| 2 | -11.8187 | -2.48454E-02 | 3.5125E-02 | -3.48093E-02 | 9.6886E-02 | -7.51579E-08 | 0 |
| 3 | -5.83058 | -1.87504E-02 | 1.55456E-01 | -3.6265E-01 | 2.92472E-01 | 3.32816E-01 | -4.27632E-01 |
| 4 | -20 | -9.59097E-02 | 2.99677E-02 | 8.7318E-02 | -2.55241E-01 | 1.09875E-01 | -4.04522E-02 |
| 6 | -5.95059 | -1.7535E-01 | 1.56379E-01 | -3.93096E-01 | 2.68545E-01 | 2.35814E-03 | -2.26124E-01 |
| 7 | -2.85888 | -1.64415E-01 | 8.82861E-02 | -1.15832E-01 | 4.99876E-02 | -2.0357E-02 | -5.77218E-03 |
| 8 | -7.5258 | -4.51427E-02 | -1.29082E-02 | 3.55455E-02 | -2.82721E-02 | -1.7558E-02 | 1.71898E-02 |
| 9 | 0.398278 | -3.5497E-02 | -4.3476E-02 | 9.87332E-03 | -3.04876E-03 | 3.84665E-03 | 1.28611E-03 |
| 10 | -1.46248 | 2.25983E-01 | -3.80811E-01 | 3.61099E-01 | -2.09491E-01 | 9.72259E-02 | -2.35294E-02 |
| 11 | -1.78164 | 8.44047E-02 | -1.14822E-01 | 1.05642E-01 | -5.63719E-02 | 2.07897E-02 | -3.54294E-03 |
| 12 | -2.12199 | -1.03624E-01 | 6.88251E-02 | -2.58817E-02 | 3.94339E-03 | -3.72738E-04 | 2.60813E-05 |
| 13 | -6.66059 | 1.59413E-02 | -1.36101E-02 | 3.25223E-02 | -1.90465E-02 | 4.36017E-03 | -3.5323E-04 |
| 14 | -1 | -8.44815E-02 | 1.98136E-02 | -2.04402E-03 | 1.55735E-04 | 3.26989E-05 | -7.3017E-06 |
| 15 | -5.48675 | -4.4667E-02 | 1.11491E-02 | -2.16933E-03 | 2.2748E-04 | -1.19224E-05 | 2.42933E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.83 | mm | 0.127 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.29 | mm | 0.0503 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 61.33 | mm | 0.491 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.23 | mm | 0.0258 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.39 | mm | 0.0271 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.83 | mm | 0.0146 | printed | TABLE-US-00027 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -1.92 | mm | 0.0154 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
