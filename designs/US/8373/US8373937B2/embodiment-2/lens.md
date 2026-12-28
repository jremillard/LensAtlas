# Miniature camera lens, 2 elements, 1.96 mm, f/2.85

- lens: US8373937B2/embodiment-2
- source: US8373937B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.96
- f_number: 2.85
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Miniaturized optical lens
system". It has 2 elements and 4 aspheric surfaces. The focal length is 1.96 mm at f/2.85, with a
half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.127 | air | stop |
| 2 | 0.51129 | 0.344 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.06601 | 0.332 | air | asphere |
| 4 | -1.18992 | 0.673 | 1.634 / 23.8 | element 2, asphere |
| 5 | -1.96262 | 0.3 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0102842 | -4.95418E-02 | 4.14473E+00 | -9.25889E+00 | -2.16113E+02 | 2.63336E+03 | -7.05992E+03 | 1.72901E+03 |
| 3 | 8.54454 | 4.80407E-01 | -1.38709E+01 | 1.62786E+02 | -1.96302E+02 | -9.37811E+03 | 4.97092E+04 | -4.01151E+03 |
| 4 | 10 | 2.00069E-01 | -3.08483E+01 | 3.24484E+02 | -9.13241E+02 | -1.00177E+04 | 5.16904E+04 | -4.69971E+04 |
| 5 | 0.0667736 | -4.87595E-01 | 5.12086E+00 | -4.54919E+01 | 1.94474E+02 | -4.49499E+02 | 5.33268E+02 | -2.57215E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.96 | mm | 0.00784 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.2 | mm | 0.0576 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
