# Miniature camera lens, 6 elements, 6.37 mm, f/2.8

- lens: US9857559B2/embodiment-8
- source: US9857559B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.37
- f_number: 2.8
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.37 mm at f/2.8, with a half field of 17 degrees.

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
- Half field: 17.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.514 | air | stop |
| 2 | 1.457 | 0.716 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.474 | 0.064 | air | asphere |
| 4 | 14.903 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.77 | 0.11 | air | asphere |
| 6 | 2.626 | 0.364 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.993 | 0.494 | air | asphere |
| 8 | -2.426 | 0.22 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.627 | 0.45 | air | asphere |
| 10 | 2.969 | 0.23 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.132 | 1.162 | air | asphere |
| 12 | 31.423 | 0.732 | 1.64 / 23.3 | element 6, asphere |
| 13 | -78.128 | 0.3 | air | asphere |
| 14 | infinity | 0.248 | 1.517 / 64.2 |  |
| 15 | infinity | 0.143 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.19802 | -8.0099E-03 | -1.6001E-02 | 4.4456E-02 | -8.9641E-02 | 7.8626E-02 | -2.9994E-02 |
| 3 | -1 | -7.6883E-02 | 1.4821E-01 | -4.6828E-02 | -1.6173E-01 | 1.918E-01 | -6.33E-02 |
| 4 | 50 | -1.7868E-01 | 3.591E-01 | -2.9209E-01 | 2.2248E-03 | 1.6403E-01 | -6.7745E-02 |
| 5 | -19.639 | -8.8066E-02 | 2.1239E-01 | -1.8604E-01 | 8.4454E-02 | 4.8885E-02 | 7.2581E-03 |
| 6 | -1 | -1.3207E-01 | 3.5258E-02 | -1.1265E-02 | 6.8727E-02 | -2.3754E-02 | 2.0157E-02 |
| 7 | -2.1192 | -4.9263E-02 | -1.1283E-01 | 6.4287E-02 | 5.4697E-03 | -5.2041E-02 | 1.8733E-02 |
| 8 | 3.0982 | 9.8721E-02 | -4.2039E-01 | 3.3086E-01 | -4.5116E-01 | 2.6965E-01 | 5.2062E-02 |
| 9 | 0.25114 | 1.6646E-01 | -3.1764E-01 | 1.2945E-01 | -2.0511E-02 | 2.7247E-02 | 2.2749E-02 |
| 10 | -50 | -3.2465E-01 | 7.445E-02 | -1.044E-01 | -2.2109E-02 | 2.2105E-03 | -4.6883E-03 |
| 11 | -6.8815 | -1.5612E-01 | 4.9819E-02 | 3.1516E-03 | -2.4433E-02 | 1.6808E-02 | -3.6805E-03 |
| 12 | -90 | -5.5455E-02 | 3.9917E-02 | -8.0167E-03 | -1.9292E-04 | 3.0708E-04 | -3.6479E-05 |
| 13 | -50 | -1.2931E-01 | 5.2352E-02 | -7.8884E-03 | 6.8734E-04 | -8.9048E-05 | 4.0997E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.37 | mm | 0.0255 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.36 | mm | 0.0429 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.88 | mm | 0.103 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -86.25 | mm | 0.69 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.52 | mm | 0.0282 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 35.12 | mm | 0.281 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
