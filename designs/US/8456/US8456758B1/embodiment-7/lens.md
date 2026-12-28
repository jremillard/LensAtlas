# Miniature camera lens, 5 elements, 3.8 mm, f/2.66

- lens: US8456758B1/embodiment-7
- source: US8456758B1
- example: Embodiment 7, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.66
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.8 mm at f/2.66, with a half field
of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.51891 | 0.534 | 1.606 / 43.9 | element 1, asphere |
| 2 | 84.2971 | -0.025 | air | asphere |
| 3 | infinity | 0.095 | air | stop |
| 4 | -6.7624 | 0.259 | 1.633 / 23.4 | element 2, asphere |
| 5 | 7.053 | 0.282 | air | asphere |
| 6 | -45.045 | 0.706 | 1.583 / 30.2 | element 3, asphere |
| 7 | 8.5394 | 0.243 | air | asphere |
| 8 | -1.5104 | 0.419 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.34495 | 0.035 | air | asphere |
| 10 | 1.22252 | 0.632 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.99207 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.548572 | -8.77589E-03 | 9.29972E-03 | -2.15965E-01 | 1.34891E-01 | -1.70676E-01 | -2.10083E-02 | 0 |
| 2 | 14.3813 | -2.19496E-01 | 1.20687E-01 | -1.21064E-01 | 1.13708E-02 | -2.6338E-02 | 6.91449E-03 | 0 |
| 4 | -11.1861 | -1.29774E-01 | 5.54426E-01 | -4.89781E-01 | 2.82006E-01 | 2.1824E-02 | 1.6502E-03 | 0 |
| 5 | 20 | 1.51549E-02 | 4.27206E-01 | -3.90354E-01 | 3.24196E-01 | 1.53074E-02 | -3.67519E-02 | 0 |
| 6 | 20 | -2.12647E-01 | -1.83439E-02 | 1.26217E-01 | -1.30879E-01 | -2.78326E-01 | 3.43775E-01 | -1.61568E-01 |
| 7 | 12.6596 | -6.87614E-02 | -1.16761E-01 | 1.41938E-01 | -5.37972E-02 | -1.00481E-02 | 7.62729E-03 | 0 |
| 8 | -21.0744 | 9.04644E-02 | -4.31735E-01 | 4.43891E-01 | -1.51897E-01 | 1.34896E-02 | -6.69945E-03 | 2.48163E-03 |
| 9 | -0.416059 | 1.30928E-01 | -1.4091E-01 | 4.4795E-02 | 6.1295E-02 | -6.87483E-03 | -2.02387E-02 | 5.61894E-03 |
| 10 | -9.95724 | -1.42413E-01 | 5.39194E-02 | -1.25394E-02 | 1.53572E-03 | 4.69226E-04 | -1.8945E-04 | 1.64383E-05 |
| 11 | -5.978 | -7.40276E-02 | 2.65036E-02 | -8.06968E-03 | 1.5993E-03 | -1.73863E-04 | 7.79377E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.42 | mm | 0.0434 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.25 | mm | 0.098 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.2 | mm | 0.0976 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -220.6 | mm | 1.76 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -222.767): element 5 is nearly powerless (f=-220.6
  printed, -222.8 from the rounded radii); the 1% gap is rounding sensitivity.
