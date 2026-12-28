# Miniature camera lens, 5 elements, 3.92 mm, f/2.8

- lens: US8908288B2/embodiment-12
- source: US8908288B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2.8
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.92 mm at f/2.8, with a
half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.375 | 0.35 | 1.722 / 29.2 | element 1, asphere |
| 2 | -8.175 | 0.161 | air | asphere |
| 3 | infinity | -0.001 | air | stop |
| 4 | 2.208 | 0.582 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.925 | 0.142 | air | asphere |
| 6 | -2.874 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 7 | -33.842 | 0.946 | air | asphere |
| 8 | -5.785 | 0.74 | 1.583 / 30.2 | element 4, asphere |
| 9 | -1.977 | 0.73 | air | asphere |
| 10 | -2.264 | 0.35 | 1.583 / 30.2 | element 5, asphere |
| 11 | 3.565 | 0.25 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -50 | -7.8118E-02 | 3.2521E-02 | 1.8003E-02 | -2.6039E-02 | 8.6328E-03 |
| 2 | -50 | -9.2364E-02 | 1.099E-01 | -3.3659E-02 | -3.2487E-02 | 3.6151E-02 |
| 4 | 2.5041 | -6.9291E-02 | 7.7555E-02 | -1.2889E-01 | 8.7358E-02 | -6.0302E-02 |
| 5 | 3.5959 | -5.3351E-02 | 1.7529E-02 | 1.6023E-02 | -4.2022E-04 | -1.9391E-02 |
| 6 | -5.909 | -1.0018E-01 | 6.7463E-02 | 4.8553E-02 | -9.0847E-02 | 6.0675E-02 |
| 7 | -50 | -1.7728E-02 | 3.0607E-02 | 1.2728E-02 | -3.5726E-02 | 2.269E-02 |
| 8 | 3.752 | -6.3044E-02 | -1.6549E-02 | -8.6479E-02 | 6.1783E-02 | -2.5086E-02 |
| 9 | -5.7248 | -6.3202E-02 | -1.7748E-02 | 7.6831E-04 | -5.9093E-03 | 3.779E-03 |
| 10 | 0.39335 | -2.8408E-02 | -3.4524E-02 | 8.6163E-03 | 7.8187E-03 | -2.3198E-03 |
| 11 | -4.0629 | -8.0276E-02 | 1.8277E-02 | -4.0652E-03 | 6.6964E-04 | -5.6074E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 78.75 | mm | 0.63 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.41 | mm | 0.0193 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.92 | mm | 0.0394 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.8 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.32 | mm | 0.0186 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
