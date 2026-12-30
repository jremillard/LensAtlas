# Wide-angle lens, 7 elements, 1.21 mm, f/2.06

- lens: US10564404B2/embodiment-1
- source: US10564404B2
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.21
- f_number: 2.06
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus including the same". It has 7 elements and 5 aspheric surfaces. The focal
length is 1.21 mm at f/2.06, with a half field of 97.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.797 | 0.9 | 1.835 / 42.7 | element 1 |
| 2 | 3.919 | 1.83 | air |  |
| 3 | 20.589 | 0.6 | 1.74 / 49.1 | element 2, asphere |
| 4 | 2.972 | 2.63 | air | asphere |
| 5 | -3.587 | 0.4 | 1.593 / 68.6 | element 3 |
| 6 | 35.081 | 1.04 | air |  |
| 7 | 6.149 | 1.4 | 1.805 / 40.9 | element 4, asphere |
| 8 | -5.47 | 0.5 | air |  |
| 9 | infinity | 0.2 | air | stop |
| 10 | infinity | 1.75 | 1.834 / 37.3 |  |
| 11 | infinity | 1.75 | 1.834 / 37.3 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | 4.415 | 1.74 | 1.722 / 54.8 | element 5 |
| 14 | -3 | 0.3 | 1.881 / 22.3 | element 6 |
| 15 | 5.362 | 0.67 | air |  |
| 16 | 3.686 | 2.2 | 1.621 / 58 | element 7, asphere |
| 17 | -3.55 | 0.61 | air | asphere |
| 18 | infinity | 0.3 | 1.517 / 64.2 |  |
| 19 | infinity | 0.3 | air |  |
| 20 | infinity | 0.5 | 1.517 / 64.2 |  |
| 21 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.94577E-03 | -7.019339E-04 | 5.341085E-05 | -1.960371E-06 | 3.028031E-08 |
| 4 | -1 | 7.913306E-03 | -4.419331E-04 | 1.00063E-04 | -2.060385E-05 | 3.270284E-06 |
| 7 | 0 | -4.00992E-03 | 1.848761E-04 | -4.211E-05 | 0 | 0 |
| 16 | 0 | -5.856829E-03 | 1.595434E-04 | -2.576744E-05 | 8.636259E-07 | 0 |
| 17 | 0 | 1.344493E-02 | -6.731368E-04 | 5.416242E-06 | 3.418867E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.21 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The iris diaphragm ST stands
  between the two lens groups, where surface 9 is.
