# Miniature camera lens, 4 elements, 2.701 mm, f/1.2

- lens: US9958641B2/embodiment-5
- source: US9958641B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.701
- f_number: 1.2
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.701 mm at
f/1.2, with a half field of 42.5 degrees.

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
- Half field: 42.4998 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.158747547 | 8 | 1.661 / 20.4 | element 1, asphere |
| 2 | 1.82361617 | 6.69 | air | asphere |
| 3 | infinity | 0.143 | air | stop |
| 4 | -42.98520341 | 1.079 | 1.565 / 58 | element 2, asphere |
| 5 | -2.998039358 | 0.229 | air | asphere |
| 6 | -1.186191791 | 0.786 | 1.661 / 20.4 | element 3, asphere |
| 7 | -2.065807718 | 0.05 | air | asphere |
| 8 | 2.969788662 | 3.757 | 1.565 / 58 | element 4, asphere |
| 9 | -2.178138596 | 0.45 | air | asphere |
| 10 | infinity | 0.85 | 1.517 / 64.13 |  |
| 11 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.5268242 | 9.775202E-05 | -6.257699E-06 | 1.353415E-07 | -9.694921E-10 |
| 2 | -0.8177104 | -2.20182E-03 | -5.079458E-05 | 4.552189E-05 | -3.61823E-06 |
| 4 | -21.31511 | -2.151681E-02 | -2.172492E-02 | 2.286686E-02 | -1.308899E-02 |
| 5 | 2.973521 | -4.795028E-02 | 1.66996E-02 | -1.561019E-02 | 3.849928E-03 |
| 6 | -0.8719402 | 6.206569E-02 | -1.408895E-02 | -9.870109E-03 | 2.23814E-03 |
| 7 | -2.536702 | 1.330541E-02 | 1.600899E-03 | -1.863735E-03 | 1.801866E-04 |
| 8 | -2.770874 | -1.217373E-02 | 2.27072E-03 | -2.673098E-04 | 1.010995E-05 |
| 9 | -2.41773 | -3.383517E-03 | 5.625596E-04 | -5.679854E-05 | 1.080656E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.70119 | mm | 0.0108 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.843327 | mm | 0.119 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.5 | mm | 0.052 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
