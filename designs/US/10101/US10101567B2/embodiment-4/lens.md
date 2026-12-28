# Wide-angle lens, 5 elements, 2.614 mm, f/1.8

- lens: US10101567B2/embodiment-4
- source: US10101567B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.614
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system for electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.614 mm at f/1.8, with a half field of 70 degrees.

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
- Half field: 69.999 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 732.4209328 | 7.58 | 1.565 / 58 | element 1, asphere |
| 2 | 10.59740388 | 8.623 | air | asphere |
| 3 | -7.754990348 | 7.854 | 1.565 / 58 | element 2, asphere |
| 4 | 38.27610311 | 1.459 | air | asphere |
| 5 | infinity | 0.912 | air | stop |
| 6 | 126.2130384 | 1.751 | 1.565 / 58 | element 3, asphere |
| 7 | -5.609309992 | 0.844 | air | asphere |
| 8 | 4.843374568 | 3.653 | 1.565 / 58 | element 4, asphere |
| 9 | -2.677937745 | 0.122 | air | asphere |
| 10 | -2.043089922 | 1.333 | 1.661 / 20.4 | element 5, asphere |
| 11 | -8.659224468 | 0.6 | air | asphere |
| 12 | infinity | 0.5 | 1.517 / 64.13 |  |
| 13 | infinity | 2.879 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 43.08762 | 4.233482E-05 | -6.198719E-08 | 1.013191E-11 | 3.47524E-14 |
| 2 | -0.03967819 | -6.798687E-05 | -3.781381E-07 | 3.022557E-08 | -3.66273E-10 |
| 3 | -0.006016415 | 1.295846E-03 | -8.278292E-06 | -7.086512E-08 | 3.016557E-09 |
| 4 | 29.07929 | 6.345969E-03 | 5.133929E-04 | -6.49799E-05 | 1.334693E-05 |
| 6 | -20.62468 | 2.985971E-03 | -2.719183E-04 | 1.838259E-05 | -4.493029E-07 |
| 7 | 0.3369824 | -1.584366E-03 | 2.888361E-05 | 1.353245E-06 | 2.022072E-07 |
| 8 | -3.939146 | 1.596285E-03 | -1.837323E-04 | 1.292017E-05 | -6.577166E-07 |
| 9 | -2.512646 | 1.686349E-03 | 1.831776E-04 | -4.474363E-05 | 2.026401E-06 |
| 10 | -2.79773 | 4.828483E-03 | -1.012626E-04 | -4.258509E-05 | 2.724608E-06 |
| 11 | -50 | 1.092722E-02 | -2.593882E-04 | -3.943501E-05 | 2.638425E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6135 | mm | 0.0105 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.044 | mm | 0.152 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.716 | mm | 0.0857 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.521 | mm | 0.0762 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.691 | mm | 0.0295 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.362 | mm | 0.0349 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -4.39802): printed focal lengths are computed at the
  555 nm reference wavelength; the V=20.4 index is a d-line value.
