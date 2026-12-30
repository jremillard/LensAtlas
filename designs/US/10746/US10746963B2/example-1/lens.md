# Camera lens, 7 elements, 18.28 mm, f/2.51

- lens: US10746963B2/example-1
- source: US10746963B2
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.28
- f_number: 2.51
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and imaging apparatus and
information device using the image-forming lens". It has 7 elements and 3 aspheric surfaces. The
focal length is 18.28 mm at f/2.51, with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.77 | 1.2 | 1.497 / 81.54 | element 1 |
| 2 | 8.251 | 5.94 | air |  |
| 3 | -20.537 | 1.2 | 1.48749 / 70.24 | element 2, asphere |
| 4 | -96.87 | 0.13 | air |  |
| 5 | 13.535 | 3.62 | 1.7725 / 49.6 | element 3 |
| 6 | -62.66 | 2 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 21.118 | 3.29 | 1.788 / 47.37 | element 4 |
| 9 | -9.881 | 1 | 1.69895 / 30.13 | element 5 |
| 10 | 18.982 | 3.85 | air |  |
| 11 | -6.605 | 1.22 | 1.84666 / 23.77 | element 6 |
| 12 | -14.621 | 0.1 | air | asphere |
| 13 | -263.01 | 5.44 | 1.854 / 40.39 | element 7 |
| 14 | -11.149 | 12.838 | air | asphere |
| 15 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.500386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -9.88622E-06 | -1.42073E-07 | -3.19806E-09 | 1.97408E-11 |
| 12 | -0.16558 | 1.59985E-04 | 1.84355E-06 | -2.65881E-08 | 1.97333E-10 |
| 14 | -0.21279 | 1.80877E-05 | 1.25436E-07 | 5.41982E-10 | 1.54602E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.28 | mm | 0.0731 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The space after surface 6, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- The F-number and the field were added in the second check from the text of the patent.
- In the aspheric table K and A6 of surface 3 and A6 of surface 12 were misread and were corrected
  in the second check.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 3 and 12 were missing or had been read wrongly.
