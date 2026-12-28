# Miniature camera lens, 3 elements, 2.89 mm, f/1.8

- lens: US9690073B2/embodiment-4
- source: US9690073B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.89
- f_number: 1.8
- half_field_deg: 37.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.89 mm at
f/1.8, with a half field of 37.76 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.761 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.025 | air | stop |
| 2 | 2.998988 | 0.893 | 1.544 / 56.09 | element 1, asphere |
| 3 | -2.159869 | 0.682 | air | asphere |
| 4 | -0.401292 | 0.215 | 1.642 / 22.46 | element 2, asphere |
| 5 | -0.635803 | 0.025 | air | asphere |
| 6 | 1.397267 | 1.444 | 1.544 / 56.09 | element 3, asphere |
| 7 | 4.15613 | 0.115 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.13 |  |
| 9 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.362696 | -1.061802E-01 | 1.443026E-01 | -1.855754E+00 | 1.030755E+01 | -3.800603E+01 | 8.939147E+01 | -1.287995E+02 |
| 3 | -16.07824 | -3.186043E-01 | 3.892705E-01 | -1.650198E+00 | 6.535161E+00 | -1.658255E+01 | 2.569899E+01 | -2.370893E+01 |
| 4 | -1.779113 | 7.275449E-01 | -2.157641E+00 | 6.151816E+00 | -9.76407E+00 | 8.106311E+00 | -2.40339E+00 | -1.223613E+00 |
| 5 | -3.128736 | -2.388256E-01 | 2.301212E+00 | -8.689047E+00 | 2.353544E+01 | -4.084789E+01 | 4.443919E+01 | -2.949477E+01 |
| 6 | -0.1005235 | -6.439017E-01 | 1.331801E+00 | -2.924987E+00 | 4.925219E+00 | -5.939244E+00 | 4.868202E+00 | -2.564171E+00 |
| 7 | -2.890826 | -7.999813E-02 | 9.268036E-03 | 5.818126E-02 | -7.513945E-02 | 4.40845E-02 | -1.422997E-02 | 2.510706E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.029344E+02 | -3.486733E+01 |
| 3 | 1.195833E+01 | -2.541992E+00 |
| 4 | 1.147289E+00 | -2.557074E-01 |
| 5 | 1.095734E+01 | -1.749401E+00 |
| 6 | 7.802818E-01 | -1.043312E-01 |
| 7 | -2.131331E-04 | 5.517283E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.629 | mm | 0.021 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.254 | mm | 0.026 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
