# Wide-angle lens, 5 elements, 2.03 mm, f/2.18

- lens: US12000991B2/embodiment-2
- source: US12000991B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: 2.18
- half_field_deg: 55.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.03 mm at f/2.18, with a half field of 55.1 degrees.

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
- Half field: 55.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.3359 | 0.464 | 1.545 / 56.1 | element 1, asphere |
| 2 | 0.9205 | 0.582 | air | asphere |
| 3 | 1.0337 | 0.934 | 1.566 / 37.4 | element 2, asphere |
| 4 | 1.6879 | 0.169 | air | asphere |
| 5 | infinity | -0.004 | air | stop |
| 6 | 2.2958 | 0.779 | 1.544 / 56 | element 3, asphere |
| 7 | -1.3907 | -0.074 | air | asphere |
| 8 | infinity | 0.329 | air |  |
| 9 | -1.8513 | 0.342 | 1.686 / 18.4 | element 4, asphere |
| 10 | -186.5672 | 0.22 | air | asphere |
| 11 | 1.0966 | 0.973 | 1.544 / 56 | element 5, asphere |
| 12 | 2.1076 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.38744 | -3.8375E-02 | 4.68228E-02 | -2.65321E-02 | 8.7328E-03 | -1.68106E-03 | 1.73205E-04 | -7.28001E-06 |
| 2 | -0.870104 | -1.31077E-01 | -1.0751E-01 | 5.87996E-01 | -9.79622E-01 | 8.46022E-01 | -4.12791E-01 | 1.07666E-01 |
| 3 | -1.92673 | 8.65444E-03 | -5.58591E-02 | -3.21722E-02 | -9.39587E-02 | 1.50556E-01 | -5.05916E-02 | 0 |
| 4 | 0.900518 | 5.23754E-02 | -2.75213E-01 | 1.0296E+00 | -6.0097E-01 | 1.13414E+00 | 0 | 0 |
| 6 | 1.0971 | 2.54965E-02 | -2.08593E-01 | 2.00206E+00 | -1.07559E+01 | 2.43491E+01 | -2.30318E+01 | 0 |
| 7 | 1.70912 | 7.58979E-02 | -1.41306E+00 | 8.10496E+00 | -2.89154E+01 | 5.82244E+01 | -6.047E+01 | 2.53331E+01 |
| 9 | 0 | -6.95299E-02 | -2.49451E+00 | 2.03599E+01 | -1.0156E+02 | 2.89692E+02 | -4.86124E+02 | 4.5442E+02 |
| 10 | -90 | -6.11462E-01 | 1.54153E+00 | -2.79644E+00 | 3.02394E+00 | -1.87163E+00 | 5.72894E-01 | -4.92513E-02 |
| 11 | -8.10931 | -6.67122E-02 | 8.84939E-02 | -6.73973E-02 | 3.09979E-02 | -8.87858E-03 | 1.54134E-03 | -1.49804E-04 |
| 12 | -1.94408 | -1.02752E-01 | 4.06628E-02 | -1.61675E-03 | -6.43926E-03 | 3.18047E-03 | -7.57903E-04 | 1.00862E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | -1.15585E-02 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | -2.09322E+02 | 3.60265E+01 |
| 10 | 0 | 0 |
| 11 | 6.7467E-06 | -8.45415E-08 |
| 12 | -7.17712E-06 | 2.1291E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.12 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.11 | mm | 0.0249 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.73 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.14 | mm | 0.0251 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
