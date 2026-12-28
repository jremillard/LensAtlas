# Miniature camera lens, 5 elements, 3.72 mm, f/1.95

- lens: US9001435B2/embodiment-2
- source: US9001435B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: 1.95
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.72 mm at f/1.95, with a
half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.378 | air | stop |
| 2 | 1.379 | 0.57 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.99 | 0.041 | air | asphere |
| 4 | 10.136 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.927 | 0.453 | air | asphere |
| 6 | -5.571 | 0.33 | 1.65 / 21.4 | element 3, asphere |
| 7 | -6.199 | 0.42 | air | asphere |
| 8 | -26.774 | 0.343 | 1.65 / 21.4 | element 4, asphere |
| 9 | 9.752 | 0.074 | air | asphere |
| 10 | 1.724 | 0.99 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.627 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.269 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.16145 | -3.0608E-02 | 1.5658E-01 | -4.1559E-01 | 5.5099E-01 | -3.2489E-01 | 3.8917E-02 | 0 |
| 3 | -7.9682 | -7.874E-02 | -1.9455E-01 | 1.1853E+00 | -2.3043E+00 | 1.9787E+00 | -6.2407E-01 | 0 |
| 4 | -26.606 | -1.3471E-01 | 3.922E-02 | 7.6151E-01 | -1.8745E+00 | 1.8404E+00 | -5.9496E-01 | 0 |
| 5 | -9.0598 | -2.9333E-02 | 1.2857E-01 | -8.2906E-03 | -5.3389E-02 | -1.7488E-01 | 4.2674E-01 | 0 |
| 6 | -26.869 | -1.6466E-01 | -2.7535E-01 | -1.291E-01 | 3.1071E+00 | -8.6632E+00 | 1.0119E+01 | -4.1657E+00 |
| 7 | -17.405 | -1.0982E-01 | -8.2462E-02 | -8.3356E-01 | 3.0549E+00 | -4.5437E+00 | 3.2842E+00 | -8.9252E-01 |
| 8 | 4.8452 | 4.0585E-01 | -8.3096E-01 | 8.4966E-01 | -6.2984E-01 | 2.6893E-01 | -5.3626E-02 | 3.5925E-03 |
| 9 | -7.2692 | 1.4758E-01 | -2.2973E-01 | 1.3346E-01 | -5.9668E-02 | 2.07E-02 | -4.1459E-03 | 3.3145E-04 |
| 10 | -2.8079 | -3.7649E-01 | 2.5521E-01 | -1.0155E-01 | 2.6054E-02 | -4.1768E-03 | 3.7791E-04 | -1.4699E-05 |
| 11 | -2.0457 | -2.0375E-01 | 1.134E-01 | -5.4308E-02 | 1.754E-02 | -3.3697E-03 | 3.4161E-04 | -1.3967E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.01 | mm | 0.0801 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -106.73 | mm | 0.854 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.96 | mm | 0.0877 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 21.13 | mm | 0.169 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
