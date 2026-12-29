# Camera lens, 9 elements, 4.719 mm, f/3.45

- lens: US9335527B2/embodiment-7
- source: US9335527B2
- example: Embodiment 7, TABLE-US-00025 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.719
- f_number: 3.45
- half_field_deg: 41.26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and electronic apparatus
including the same". It has 9 elements and 7 aspheric surfaces. The focal length is 4.719 mm at
f/3.45, with a half field of 41.26 degrees.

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
- Half field: 41.2597 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.7934 | 0.5081 | 1.92286 / 20.88 | element 1 |
| 2 | 13.214 | 2.5369 | 1.61738 / 63.71 | element 2 |
| 3 | -129.7838 | 0.506 | air | asphere |
| 4 | -56.4057 | 0.4 | 1.8061 / 40.73 | element 3 |
| 5 | 5.5438 | 2.0524 | air |  |
| 6 | -310.7674 | 0.6216 | 1.5147 / 63.78 | element 4, asphere |
| 7 | 8.2717 | 0.1002 | air | asphere |
| 8 | 8.2853 | 1.2258 | 2.1042 / 17.02 | element 5 |
| 9 | 14.6716 | 11.564 | air |  |
| 10 | 4.4415 | 1.5114 | 1.589 / 61.05 | element 6, asphere |
| 11 | -12.6054 | 0.1033 | air | asphere |
| 12 | 5.261 | 0.9848 | 1.6258 / 35.74 | element 7 |
| 13 | 44.6425 | 0.35 | 1.805 / 25.45 | element 8 |
| 14 | 3.1631 | 4.234 | air |  |
| 15 | 32.3776 | 1.6995 | 1.5312 / 56.51 | element 9, asphere |
| 16 | -12.8361 | 3.781 | air | asphere |
| 17 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.236 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.45965E-05 | 1.684941E-08 | -3.870249E-10 | 0 |
| 6 | 10 | -2.347637E-03 | 1.304408E-04 | -3.035511E-06 | 5.383683E-08 |
| 7 | 0.221769 | -2.660925E-03 | 1.544761E-04 | -3.716309E-06 | 5.186998E-08 |
| 10 | -0.602387 | -3.332244E-04 | -1.216785E-05 | 1.203706E-05 | -9.609274E-07 |
| 11 | -9.66609 | 2.462528E-04 | 1.020991E-05 | 1.173059E-05 | -1.365904E-06 |
| 15 | -10 | 1.21087E-03 | -1.416792E-04 | 8.200218E-06 | -1.731152E-07 |
| 16 | -0.565036 | 1.870443E-03 | -2.117025E-04 | 1.120983E-05 | -2.219194E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7191 | mm | 0.0189 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
