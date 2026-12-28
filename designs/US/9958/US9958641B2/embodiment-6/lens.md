# Miniature camera lens, 4 elements, 3.367 mm, f/1.2

- lens: US9958641B2/embodiment-6
- source: US9958641B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.367
- f_number: 1.2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.367 mm at
f/1.2, with a half field of 37.5 degrees.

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
- Half field: 37.5011 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.95863338 | 6.02 | 1.661 / 20.4 | element 1, asphere |
| 2 | 2.434282258 | 0.728 | air | asphere |
| 3 | infinity | 0.161 | air | stop |
| 4 | -7.728649238 | 2.654 | 1.565 / 58 | element 2, asphere |
| 5 | -2.914557811 | 0.05 | air | asphere |
| 6 | 4.102591718 | 4.13 | 1.565 / 58 | element 3, asphere |
| 7 | -2.086869307 | 0.05 | air | asphere |
| 8 | 44.45850299 | 1.236 | 1.661 / 20.4 | element 4, asphere |
| 9 | 2.380045645 | 0.45 | air | asphere |
| 10 | infinity | 0.85 | 1.517 / 64.13 |  |
| 11 | infinity | 0.252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.502009 | 1.121387E-03 | 1.514408E-05 | -7.089904E-07 | 2.290982E-08 |
| 2 | -2.427431 | 3.90567E-02 | 2.621951E-02 | -2.017899E-02 | 9.249652E-03 |
| 4 | -50 | -1.517579E-02 | 5.586381E-03 | -3.97255E-03 | 1.362984E-03 |
| 5 | -2.331405 | -1.713765E-02 | -7.094846E-04 | 2.227212E-04 | -5.663162E-05 |
| 6 | -3.1767 | 1.067811E-03 | 3.142067E-04 | -4.901202E-05 | 1.915013E-06 |
| 7 | -5.478225 | -3.357851E-03 | 5.657456E-04 | -6.632229E-05 | 2.970023E-06 |
| 8 | -46.04642 | -1.012794E-02 | -8.637325E-04 | 2.215609E-04 | -8.559786E-06 |
| 9 | -10.14863 | -1.870754E-02 | 2.178348E-03 | -1.297466E-04 | 4.809582E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36741 | mm | 0.0135 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.106032 | mm | 0.0568 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.88 | mm | 0.055 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.82 | mm | 0.0306 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
