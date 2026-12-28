# Miniature camera lens, 7 elements, 3.886 mm, f/1

- lens: US10078199B2/embodiment-4
- source: US10078199B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.886
- f_number: 1
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.886 mm at
f/1, with a half field of 32.5 degrees.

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
- Half field: 32.4996 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.68770294 | 1.593 | 1.565 / 58 | element 1, asphere |
| 2 | 5.966711241 | 2.761 | air | asphere |
| 3 | 10.67659157 | 0.416 | 1.565 / 57.99 | element 2, stop, asphere |
| 4 | 6.981489945 | 1.066 | air | asphere |
| 5 | 14.14388485 | 24.241 | 1.661 / 20.4 | element 3, asphere |
| 6 | 10.33320715 | 1.163 | air | asphere |
| 7 | infinity | -1.113 | air |  |
| 8 | 9.59719995 | 5.435 | 1.565 / 58 | element 4, asphere |
| 9 | -5.601379117 | 0.05 | air | asphere |
| 10 | 11.68231418 | 2.635 | 1.514 / 56.8 | element 5, asphere |
| 11 | 5.168138235 | 3.562 | air | asphere |
| 12 | 4.563074171 | 4.976 | 1.565 / 58 | element 6, asphere |
| 13 | 4.38790537 | 0.885 | air | asphere |
| 14 | 3.52584168 | 1.03 | 1.565 / 58 | element 7, asphere |
| 15 | 6.349618178 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 26.92929 | -6.527203E-05 | -8.847359E-07 | 2.183372E-08 | -1.712347E-10 |
| 2 | -0.4904786 | -5.107877E-04 | 8.669545E-07 | 1.448861E-07 | -1.088645E-09 |
| 3 | -2.100232 | -6.453453E-05 | -2.896494E-07 | 1.034881E-07 | -3.023756E-09 |
| 4 | -0.2791895 | -2.790492E-05 | -5.9303E-06 | -3.355335E-07 | 1.810344E-09 |
| 5 | -2.495793 | 1.501929E-04 | 1.329745E-06 | -1.810532E-07 | 2.153237E-09 |
| 6 | 2.188255 | -2.282977E-04 | -1.473437E-05 | -3.914846E-08 | 9.672767E-10 |
| 8 | 0.4143166 | -3.501106E-05 | -6.175463E-06 | -2.672832E-07 | 6.044887E-09 |
| 9 | -5.938319 | -2.155511E-04 | 3.480828E-06 | -1.300815E-08 | -6.344419E-09 |
| 10 | 1.62653 | 8.868171E-05 | -1.794863E-05 | 2.475547E-09 | -8.117028E-09 |
| 11 | -7.869428 | -9.564321E-04 | 1.265197E-05 | -8.816919E-07 | 1.354039E-08 |
| 12 | -0.2555714 | -6.509558E-04 | 1.222273E-05 | -7.194922E-07 | -1.875519E-08 |
| 13 | -1.192873 | 2.090873E-03 | 7.379816E-04 | -3.84449E-05 | 4.074203E-06 |
| 14 | -5.653435 | 6.988227E-03 | -1.741434E-03 | 1.744752E-04 | -1.785205E-05 |
| 15 | -10.6181 | -7.926224E-04 | -9.414969E-04 | -2.728742E-05 | 2.904129E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8861 | mm | 0.0155 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.553 | mm | 0.0924 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -37.101 | mm | 0.297 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 37.232 | mm | 0.298 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.168 | mm | 0.0573 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.843 | mm | 0.167 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.742 | mm | 0.174 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.357 | mm | 0.0989 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 37.8861): printed focal lengths are computed at the
  555 nm reference wavelength; the table's V=20.4 index is a d-line value (+0.006 at 555 nm
  reproduces the print).
