# Camera lens, 14 elements, 56.68 mm, f/3.61

- lens: US10095009B2/example-2
- source: US10095009B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.68
- f_number: 3.61
- half_field_deg: 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 2 aspheric surfaces. The focal length is 56.68 mm at f/3.61, with a half field of 13.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.9997 | 4.3 | 1.58913 / 61.14 | element 1 |
| 2 | 32728.3506 | 0.1 | air |  |
| 3 | 103.5029 | 1.71 | 1.57501 / 41.5 | element 2 |
| 4 | 37.1562 | 7.1 | 1.497 / 81.54 | element 3 |
| 5 | 800.698 | 13.943 | air |  |
| 6 | -138.7104 | 0.84 | 1.883 / 40.76 | element 4 |
| 7 | 50.2907 | 2.082 | air |  |
| 8 | -39.0158 | 0.85 | 1.72916 / 54.68 | element 5 |
| 9 | 41.0606 | 2.3 | 1.92286 / 20.88 | element 6 |
| 10 | 699.9873 | 16.147 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 31.9576 | 3.2 | 1.72777 / 40.33 | element 7, asphere |
| 13 | 165.8017 | 6.466 | air | asphere |
| 14 | 46.3121 | 5.75 | 1.43387 / 95.2 | element 8 |
| 15 | -25.9999 | 0.3 | air |  |
| 16 | 36.9852 | 1 | 1.84666 / 23.78 | element 9 |
| 17 | 18.6214 | 6.416 | air |  |
| 18 | 27.9645 | 3.91 | 1.757 / 47.82 | element 10 |
| 19 | -39.7835 | 0.85 | 1.801 / 34.97 | element 11 |
| 20 | 98.376 | 14.41 | air |  |
| 21 | 2313.4207 | 2.473 | 1.92286 / 18.9 | element 12 |
| 22 | -69.8033 | 1 | 1.72916 / 54.68 | element 13 |
| 23 | 27.5001 | 7.289 | air |  |
| 24 | infinity | 4 | 1.48749 / 70.23 | element 14 |
| 25 | -56.2921 | 18.919 | air |  |
| 26 | infinity | 0.59 | 1.54763 / 54.98 |  |
| 27 | infinity | 0.81 | air |  |
| 28 | infinity | 1.45 | 1.54763 / 54.98 |  |
| 29 | infinity | 0.5 | air |  |
| 30 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 31 | infinity | 1.119 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -1.3337754E-05 | 4.4407315E-06 | -3.8106054E-06 | 4.3233926E-07 | -1.7323699E-08 | -1.1735316E-09 | 9.8451835E-11 |
| 13 | 0 | -3.3469314E-06 | 1.4768925E-05 | -3.0380374E-07 | -2.703758E-07 | 4.4505911E-08 | -3.7651521E-10 | -3.4772994E-10 |

| surface | A10 |
|---|---|
| 12 | -5.5841669E-12 |
| 13 | 1.4037679E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.68 | mm | 0.227 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
