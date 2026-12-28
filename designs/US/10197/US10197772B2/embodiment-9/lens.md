# Miniature camera lens, 5 elements, 3.82 mm, f/1.85

- lens: US10197772B2/embodiment-9
- source: US10197772B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 1.85
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.82 mm at f/1.85, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.934 | 2.162 | 1.883 / 40.8 | element 1, asphere |
| 2 | 17.686 | 3.187 | air | asphere |
| 3 | -6.504 | 3.7 | 1.544 / 55.9 | element 2, asphere |
| 4 | -3.961 | 0.11 | air | asphere |
| 5 | -10.382 | 2.484 | 1.658 / 50.9 | element 3, asphere |
| 6 | -7.551 | 0.365 | air | asphere |
| 7 | infinity | 4.25 | air | stop |
| 8 | 3.655 | 2.128 | 1.534 / 55.9 | element 4, asphere |
| 9 | -2.181 | 0.23 | air | asphere |
| 10 | -1.087 | 0.8 | 1.639 / 23.5 | element 5, asphere |
| 11 | -2.845 | 2.015 | air | asphere |
| 12 | infinity | 0.55 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 1.323 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -36.424 | 8.3097E-04 | -5.5357E-06 | 3.5969E-07 | -9.9096E-09 |
| 2 | 17.109 | 1.1327E-03 | -2.0941E-04 | 2.1132E-05 | -8.9367E-07 |
| 3 | -0.35556 | -1.1848E-02 | -4.7834E-06 | 0 | 0 |
| 4 | -0.27786 | 4.5001E-03 | 8.3893E-05 | 0 | 0 |
| 5 | -0.092679 | 3.6104E-03 | -1.3294E-04 | 0 | 0 |
| 6 | 1.5445 | -1.9589E-03 | 7.6693E-05 | 0 | 0 |
| 8 | -1.9243 | 8.0769E-04 | -8.736E-04 | 4.4401E-08 | 4.9933E-06 |
| 9 | -9.8114 | 4.469E-03 | -2.1113E-03 | 2.2659E-04 | -3.0508E-06 |
| 10 | -4.5284 | 3.2456E-02 | -7.0952E-03 | 7.9468E-04 | -3.0929E-05 |
| 11 | -22.476 | 4.6968E-02 | -8.7426E-03 | 7.6179E-04 | -2.6658E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.8 | mm | 0.0624 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.32 | mm | 0.0986 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 31.2 | mm | 0.25 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.35 | mm | 0.0268 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
