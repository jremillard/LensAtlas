# Wide-angle lens, 10 elements, 4.15 mm, f/1.61

- lens: US9726867B2/example-3
- source: US9726867B2
- example: Example 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 1.61
- half_field_deg: 63.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 2 aspheric surfaces. The focal length is 4.15 mm at
f/1.61, with a half field of 63.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.6109 | 1.1 | 1.58313 / 59.38 | element 1 |
| 2 | 13.8811 | 5.1479 | air |  |
| 3 | 54.522 | 1.1 | 1.62041 / 60.29 | element 2 |
| 4 | 10.2456 | 9.3591 | air |  |
| 5 | -25.6499 | 4.6054 | 1.59522 / 67.74 | element 3 |
| 6 | 17.1941 | 4.0501 | 1.738 / 32.26 | element 4 |
| 7 | -257.1314 | 15.1567 | air |  |
| 8 | infinity | 7.9636 | air | stop |
| 9 | 12.9349 | 3.1313 | 1.497 / 81.61 | element 5, asphere |
| 10 | -311.8984 | 0.6768 | air | asphere |
| 11 | 45.6652 | 0.7624 | 1.48749 / 70.23 | element 6 |
| 12 | 9.9025 | 4.9423 | 1.497 / 81.54 | element 7 |
| 13 | -15.4488 | 0.2585 | air |  |
| 14 | 39.0656 | 2.2483 | 1.801 / 34.97 | element 8 |
| 15 | 7.4553 | 3.6807 | 1.497 / 81.54 | element 9 |
| 16 | -30.2999 | 0.7395 | air |  |
| 17 | 134.5225 | 3.5815 | 1.48749 / 70.23 | element 10 |
| 18 | 40.2076 | 5 | air |  |
| 19 | infinity | 1 | 1.51633 / 64.14 |  |
| 20 | infinity | 2.9667 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 9 | -0.42182936 | -4.3996971E-05 | 3.7835462E-06 | 3.8817849E-06 | -1.8838967E-06 | 2.6303017E-07 | -8.1721041E-09 | -1.2541756E-09 |
| 10 | -47.443129 | 1.858564E-04 | -2.3767054E-05 | 9.438347E-06 | -1.3218988E-06 | -5.5573829E-08 | 2.7717808E-08 | -2.4435784E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
