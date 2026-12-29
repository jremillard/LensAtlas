# Camera lens, 9 elements, 4.84 mm, f/3.45

- lens: US9335527B2/embodiment-6
- source: US9335527B2
- example: Embodiment 6, TABLE-US-00021 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: 3.45
- half_field_deg: 40.54
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and electronic apparatus
including the same". It has 9 elements and 7 aspheric surfaces. The focal length is 4.84 mm at
f/3.45, with a half field of 40.54 degrees.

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
- Half field: 40.5434 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.7182 | 0.5 | 1.92286 / 20.88 | element 1 |
| 2 | 13.7768 | 2.3651 | 1.61738 / 63.71 | element 2 |
| 3 | -91.2728 | 0.538 | air | asphere |
| 4 | -44.2167 | 0.4 | 1.8061 / 40.73 | element 3 |
| 5 | 5.9914 | 1.9629 | air |  |
| 6 | -310.7674 | 0.5833 | 1.5147 / 63.78 | element 4, asphere |
| 7 | 8.2957 | 0.1 | air | asphere |
| 8 | 7.9309 | 1.2708 | 2.1042 / 17.02 | element 5 |
| 9 | 13.193 | 11.747 | air |  |
| 10 | 4.3999 | 1.4401 | 1.589 / 61.05 | element 6, asphere |
| 11 | -13.5025 | 0.1 | air | asphere |
| 12 | 5.1433 | 0.8903 | 1.6258 / 35.74 | element 7 |
| 13 | 23.0818 | 0.35 | 1.805 / 25.45 | element 8 |
| 14 | 3.1431 | 4.42 | air |  |
| 15 | 32.3776 | 1.6137 | 1.5312 / 56.51 | element 9, asphere |
| 16 | -13.7628 | 3.781 | air | asphere |
| 17 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.521287E-05 | 1.373912E-08 | -4.253255E-10 | 0 |
| 6 | 10 | -2.336259E-03 | 1.298976E-04 | -2.775527E-06 | 4.342168E-08 |
| 7 | 0.436746 | -2.600253E-03 | 1.584745E-04 | -3.89571E-06 | 6.347384E-08 |
| 10 | -0.608667 | -3.443648E-04 | -1.122422E-05 | 1.326415E-05 | -1.285796E-06 |
| 11 | -9.947756 | 2.571124E-04 | 8.147455E-06 | 1.094288E-05 | -1.03113E-06 |
| 15 | -0.871209 | 1.31353E-03 | -1.385977E-04 | 8.107026E-06 | -1.688482E-07 |
| 16 | -2.34278 | 1.948952E-03 | -2.103154E-04 | 1.134154E-05 | -2.256293E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.0194 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
