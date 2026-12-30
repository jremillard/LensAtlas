# Miniature camera lens, 4 elements, 5.55 mm, f/2.93

- lens: US7982978B2/embodiment-7
- source: US7982978B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: 2.93
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Tamron Co., Ltd. from the patent "Imaging lens". It has 4 elements and 6
aspheric surfaces. The focal length is 5.55 mm at f/2.93.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.88.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6549 | 1.597 | 1.525 / 56.2 | element 1, asphere |
| 2 | -2.02053 | 0.81 | 1.586 / 29.9 | element 2 |
| 3 | -6.12879 | 0.624 | air | asphere |
| 4 | -1.18289 | 0.728 | 1.586 / 29.9 | element 3, asphere |
| 5 | -1.82113 | 0.243 | air | asphere |
| 6 | 2.9694 | 1.537 | 1.525 / 56.2 | element 4, asphere |
| 7 | 2.36034 | 0.49 | air | asphere |
| 8 | infinity | 0.16 | 1.517 / 64.2 |  |
| 9 | infinity | 1.001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.1456 | -1.1554E-02 | 2.7909E-02 | -8.1322E-02 | 2.796E-02 | 3.5069E-02 | -1.876E-02 | -4.104E-02 | 2.5394E-02 |
| 3 | 15.37508 | 3.8243E-02 | -6.8852E-02 | 1.25E-02 | 1.3566E-02 | -6.0729E-03 | -1.5126E-02 | -6.8507E-03 | 9.549E-03 |
| 4 | -0.33783 | 6.7024E-02 | -3.7942E-02 | -3.104E-03 | 8.381E-03 | -2.2691E-04 | -1.19E-02 | -3.3813E-03 | 1.7174E-02 |
| 5 | -0.56503 | 2.7997E-02 | -4.2903E-02 | -1.8395E-02 | 1.3989E-02 | 1.0886E-02 | 3.4923E-03 | 5.1587E-04 | -1.5298E-03 |
| 6 | -5.82771 | 5.4742E-02 | -1.5264E-01 | 3.9188E-02 | 1.8601E-02 | -6.4017E-04 | -3.0013E-03 | -9.0033E-04 | 4.6109E-04 |
| 7 | -1.00965 | 1.0458E-02 | -6.5312E-02 | 2.9784E-03 | 6.0879E-03 | 1.1105E-03 | -4.9924E-04 | -2.2353E-04 | 5.4487E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: half of the diameter 7.76 mm of the image circle (2Y) that the text prints.
